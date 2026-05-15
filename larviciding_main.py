#!/usr/bin/env python3

import pathlib  # for a join

# idmtools ...
from idmtools.builders import SweepArm, ArmType, ArmSimulationBuilder
from idmtools.core.platform_factory import Platform
from idmtools.entities.experiment import Experiment
from idmtools.utils.filter_simulations import FilterItem
from itertools import product

# emodpy
from emodpy.emod_task import EMODTask
from emodpy_malaria.reporters.builtin import add_report_vector_stats, add_report_vector_genetics, add_malaria_summary_report

from helpers import *
import params as params
import manifest as manifest

from functools import partial
import pandas as pd


def get_serialization_paths(platform, serialization_exp_id):
    exp = Experiment.from_id(serialization_exp_id, children=False)
    exp.simulations = platform.get_children(exp.id, exp.item_type,
                                            children=["tags", "configuration", "files", "hpc_jobs"])

    sim_dict = {'Larval_Capacity_arabiensis': [], 'Larval_Capacity_funestus': [], 'Outpath': []}
    for simulation in exp.simulations:
        # if simulation.tags['Run_Number'] == 0:
        string = simulation.get_platform_object().hpc_jobs[0].working_directory.replace('internal.idm.ctr', 'mnt')
        string = string.replace('\\', '/')
        string = string.replace('IDM2', 'idm2')

        sim_dict['Larval_Capacity_arabiensis'] += [float(simulation.tags['Larval_Capacity_arabiensis'])]
        sim_dict['Larval_Capacity_funestus'] += [float(simulation.tags['Larval_Capacity_funestus'])]
        sim_dict['Outpath'] += [string]

    df = pd.DataFrame(sim_dict)
    return df


def general_sim(serialization=0, serialized_exp_id=None):
    """
    This function is designed to be a parameterized version of the sequence of things we do
    every time we run an emod experiment.
    """

    # Create a platform
    # Show how to dynamically set priority and node_group
    platform = Platform("SLURM")

    # create EMODTask
    print("Creating EMODTask (from files)...")

    task = EMODTask.from_default2(
        config_path="my_config.json",
        eradication_path=manifest.eradication_path,
        ep4_custom_cb=None,
        campaign_builder=None,
        schema_path=manifest.schema_file,
        param_custom_cb=set_param_fn,
        demog_builder=build_demog,
    )
    task.set_sif(manifest.sif_path)

    # Create simulation sweep with builder
    builder = ArmSimulationBuilder()

    # Add asset
    task.common_assets.add_asset("/Volumes/My_Space/Work/Github/malaria-larviciding/download/schema.json")

    if serialized_exp_id:
        # Seriaization dataframe
        serialized_population_path_df = get_serialization_paths(platform=platform,
                                                                serialization_exp_id=serialized_exp_id)

        # define our first sweep Sweep Arm
        arm = SweepArm(type=ArmType.cross)

        # Sweep funestus and arabiensis larval capacity
        funestus = [9.55]
        arabiensis = [8.4]
        lh_prod = list(product(funestus, arabiensis))
        species = ['funestus', 'arabiensis']
        func = partial(update_serialize, species=species, serialization=serialization, sim_duration=8* 365,
                       serialized_population_path_df=serialized_population_path_df)
        arm.add_sweep_definition(func, lh_prod)

        # Sweep run number
        arm.add_sweep_definition(sweep_sim_random_seed, range(params.nSims))

        # Create baseline
        func = partial(update_camp_type, serialize=serialization, sim_duration=8*365)
        arm.add_sweep_definition(func, [(True, 0, 0, 0, 0, 0, 0, 0)])
        builder.add_arm(arm)

        # Sweep campaign parameters
        baseline = [False]
        start_times = [91, 121, 152, 182, 366] #32, 91, 152, 213, 274, 335
        coverages = [0, .4, .5, .6, .7, .8] #0, .4, .5, .6, .7, .8
        retreatment_interval = [14] #7, 14
        campaign_duration = [120] # 90, 120, 150, 180
        ITN_Start_times = [305] #305
        ITN_coverages = [0, (.99*.41), (.9*.9)] #0, (.99*.41), (.9*.9)
        Target_species = ['An. funestus', 'An. arabiensis', 'Both species'] #'An. funestus', 'An. arabiensis', 'Both species'
        larv_params = list(product(baseline, start_times, coverages, retreatment_interval, campaign_duration,
                                   ITN_Start_times, ITN_coverages, Target_species))
        func = partial(update_camp_type, serialize=serialization, sim_duration=8*365)
        arm.add_sweep_definition(func, larv_params)

        # arm.add_sweep_definition(sweep_resistance, Target_species)

        builder.add_arm(arm)

        # Experiment name
        exp_name = params.exp_name

        # Add reporter
        # ReportVectorStats

        add_report_vector_stats(task, manifest, species_list=["funestus", "arabiensis"],
                                stratify_by_species=1, include_gestation=0)

        # # Malaria summary report
        # add_malaria_summary_report(task, manifest, age_bins=[5, 15, 125], reporting_interval=(365),
        #                            filename_suffix='Annual', end_day=(6*365), max_number_reports=100)

        # ReportInterventionPopAvg
        # add_report_intervention_pop_avg(task, manifest, must_have_intervention='Larvicides')


        add_report_vector_genetics(task, manifest, species='arabiensis', include_vector_state = 0,
                                   stratify_by = 'GENOME')

        add_report_vector_genetics(task, manifest, species='funestus', include_vector_state=0,
                                   stratify_by='GENOME')

        add_report_vector_genetics(task, manifest, species='arabiensis', include_vector_state = 0,
                                   stratify_by = 'ALLELE_FREQ')

        add_report_vector_genetics(task, manifest, species='funestus', include_vector_state=0,
                                   stratify_by='ALLELE_FREQ')


    else:
        # define our first sweep Sweep Arm
        arm = SweepArm(type=ArmType.cross)

        # Sweep funestus and arabiensis larval capacity
        # funestus = [10]
        # arabiensis = [9]
        funestus = [ 9.5, 9.55, 9.6, 9.65, 9.7]
        arabiensis = [8.4, 8.45, 8.5, 8.6, 8.65, 8.7]
        lh_prod = list(product(funestus, arabiensis))
        species = ['funestus', 'arabiensis']
        func = partial(update_serialize, species=species, serialization=serialization, sim_duration=40 * 365,
                       serialized_population_path_df=None)
        arm.add_sweep_definition(func, lh_prod)

        # Sweep random seed
        arm.add_sweep_definition(sweep_sim_random_seed, [0])

        # Sweep campaign
        baseline = [True]
        start_times = [0]
        coverages = [0]
        retreatment_interval = [0]
        campaign_duration = [0]
        ITN_Start_times = [0]
        ITN_coverages = [0]
        Target_species = [0]
        larv_params = list(product(baseline, start_times, coverages, retreatment_interval, campaign_duration,
                                   ITN_Start_times, ITN_coverages, Target_species))
        func = partial(update_camp_type, serialize=serialization, sim_duration=40 * 365)
        arm.add_sweep_definition(func, larv_params)

        add_report_vector_genetics(task, manifest, species='arabiensis', include_vector_state = 0,
                                   stratify_by = 'GENOME')

        add_report_vector_genetics(task, manifest, species='funestus', include_vector_state = 0,
                                   stratify_by='GENOME')

        builder.add_arm(arm)
        exp_name = params.exp_name + '_serialization'

    # create experiment from builder
    print(f"Prompting for COMPS creds if necessary...")
    experiment = Experiment.from_builder(builder, task, name=exp_name)

    # The last step is to call run() on the ExperimentManager to run the simulations.
    experiment.run(wait_until_done=True, platform=platform)

    # Check result
    if not experiment.succeeded:
        print(f"Experiment {experiment.uid} failed.\n")
        exit()

    print(f"Experiment {experiment.uid} succeeded.")

    # Save experiment id to file
    with open("COMPS_ID", "w") as fd:
        fd.write(experiment.uid.hex)
    print()
    print(experiment.uid.hex)


if __name__ == "__main__":
    # TBD: user should be allowed to specify (override default) erad_path and input_path from command line
    # plan = EradicationBambooBuilds.MALARIA_LINUX
    # print("Retrieving Eradication and schema.json from Bamboo...")
    # get_model_files( plan, manifest )
    # print("...done.")

    serialization = 0
    serialization_experiment_id = '52357cb4-98d8-ef11-aa1b-b88303911bc1' # Enter experiment ID here

    # serialization = 1
    # serialization_experiment_id = None

    general_sim(serialization=serialization, serialized_exp_id=serialization_experiment_id)
