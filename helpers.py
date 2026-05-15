import os
import numpy as np
import pandas as pd
import datetime
from functools import partial
import manifest as manifest

import emod_api.demographics.Demographics as Demographics

from emodpy_malaria import malaria_config as malconf
from emodpy_malaria import vector_config as vecconf
from emodpy_malaria.interventions.treatment_seeking import add_treatment_seeking
from emodpy_malaria.interventions.larvicide import add_larvicide
from emodpy_malaria.interventions.usage_dependent_bednet import add_scheduled_usage_dependent_bednet
from emodpy_malaria.vector_config import add_insecticide_resistance

from emodpy_malaria.reporters.builtin import add_malaria_summary_report

from emodpy_malaria.malaria_vector_species_params import species_params


import emod_api.campaign as camp


def sweep_sim_random_seed(simulation, value):
    simulation.task.config.parameters.Run_Number = value
    return {"Run_Number": value}


def sweep_sim_larval_capacity(simulation, species, value):
    for j, s in enumerate(species):
        for i, vsp in enumerate(simulation.task.config.parameters.Vector_Species_Params):
            if vsp['Name'] == s:
                simulation.task.config.parameters.Vector_Species_Params[i].Habitats[0]['Max_Larval_Capacity'] \
                    = pow(10, value[j])

    # return {f"Larval_Capacity_{species}": value}
    return None


def update_serialize(simulation, larval_multiplier, species, serialization=0, sim_duration=40 * 365,
                     serialized_population_path_df=None):
    if serialization:
        simulation.task.config.parameters.Simulation_Duration = sim_duration
        simulation.task.config.parameters.Serialization_Time_Steps = [sim_duration]
        simulation.task.config.parameters.Serialized_Population_Reading_Type = 'NONE'
        simulation.task.config.parameters.Serialized_Population_Writing_Type = 'TIMESTEP'
        sweep_sim_larval_capacity(simulation, species, value=larval_multiplier)

    else:
        serialized_population_path = serialized_population_path_df[
            (serialized_population_path_df['Larval_Capacity_' + species[0]] == larval_multiplier[0])
            & (serialized_population_path_df['Larval_Capacity_' + species[1]] == larval_multiplier[1])][
            'Outpath'].values[0]
        simulation.task.config.parameters.Simulation_Duration = sim_duration
        simulation.task.config.parameters.Serialization_Mask_Node_Read = 0
        simulation.task.config.parameters.Serialization_Mask_Node_Write = 0
        simulation.task.config.parameters.Serialized_Population_Path = os.path.join(serialized_population_path,
                                                                                    'output')

        simulation.task.config.parameters.Serialized_Population_Reading_Type = 'READ'
        simulation.task.config.parameters.Serialized_Population_Writing_Type = 'NONE'
        simulation.task.config.parameters.Serialized_Population_Filenames = ['state-14600.dtk']
        sweep_sim_larval_capacity(simulation, species, value=larval_multiplier)

    lh_dict = dict(zip([f'Larval_Capacity_{s}' for s in species], larval_multiplier))
    return_dict = {"Serialization": serialization}
    return_dict.update(lh_dict)

    return return_dict


def update_camp_type(simulation, larv_params, serialize=0, sim_duration=40 * 365):
    # simulation.task.config.parameters.Run_Number = value

    build_camp_partial = partial(build_camp, serialize=serialize, sim_duration=sim_duration, larv_params=larv_params)

    insecticide_name = simulation.task.config.parameters.Insecticides[0]['Name']

    if insecticide_name == 'bti':
        # Set the resistance species_id for funestus and arabiensis
        for resistance in simulation.task.config.parameters.Insecticides[0].Resistances:
            if larv_params[7] == 'Both species':
                resistance['Species'] = 'arabiensis'
                resistance['Killing_Modifier'] = 0
                resistance['Blocking_Modifier'] = 0
                resistance['Repelling_Modifier'] = 0
                resistance['Larval_Killing_Modifier'] = 1

            elif larv_params[7] == 'An. funestus':
                resistance['Species'] = 'arabiensis'
                resistance['Killing_Modifier'] = 0
                resistance['Blocking_Modifier'] = 0
                resistance['Repelling_Modifier'] = 0
                resistance['Larval_Killing_Modifier'] = .08

            elif larv_params[7] == 'An. arabiensis':
                resistance['Species'] = 'funestus'
                resistance['Killing_Modifier'] = 0
                resistance['Blocking_Modifier'] = 0
                resistance['Repelling_Modifier'] = 0
                resistance['Larval_Killing_Modifier'] = .08

        # Malaria summary report
        # for startday_summary in (1, 32, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335):
        add_malaria_summary_report(simulation.task, manifest=manifest, start_day=larv_params[1],
                                   age_bins=[5, 15, 125], reporting_interval=365, filename_suffix='Annual',
                                   end_day=(8*365), max_number_reports=(8*365))

    simulation.task.create_campaign_from_callback(build_camp_partial)

    return {"Baseline": larv_params[0], 'Start_Day': larv_params[1], 'Coverage': larv_params[2],
            'Retreatment_interval': larv_params[3], 'Campaign duration': larv_params[4], 'ITN_Start_Day': larv_params[5],
            'ITN_coverage': larv_params[6], 'Target species': larv_params[7]}


def build_camp(larv_params, serialize=0, sim_duration=40 * 365):
    """
    Build a campaign input file for the DTK using emod_api.
    Right now this function creates the file and returns the filename. If calling code just needs an asset that's fine.
    """

    # This isn't desirable. Need to think about right way to provide schema (once)
    camp.set_schema(manifest.schema_file)

    if not serialize:
        add_treatment_seeking(camp, targets=[{"trigger": "NewClinicalCase", "coverage": 0.8, "agemin": 0,
                                              "agemax": 125, "seek": 0.695, "rate": 0.3},
                                             {"trigger": "NewSevereCase", "coverage": 0.8, "seek": 0.8, "rate": 0.5}],
                              drug=['Artemether', 'Lumefantrine'],
                              start_day=0,
                              broadcast_event_name='Received_Treatment')

        if not larv_params[0]:
            for itndays in range(int(np.ceil(sim_duration / (3 * 365)))):
                    if itndays > 0:
                        add_scheduled_usage_dependent_bednet(camp, start_day=larv_params[5] + (365 * 3 * itndays),
                                                             demographic_coverage=larv_params[6],
                                                             insecticide='Permethrin',
                                                             discard_config={'Expiration_Period_Distribution':
                                                                                 "EXPONENTIAL_DISTRIBUTION",
                                                                             'Expiration_Period_Exponential': 730},
                                                             blocking_initial_effect=0.95,
                                                             blocking_decay_time_constant=730,
                                                             killing_initial_effect=0.7,
                                                             killing_decay_time_constant=1460)

            for days in range((365 * 5), sim_duration, 365):  # I have added this so that larviciding is done every year starting at the fourth  year
                if days < (365*2)+1

                for i in range(int(np.ceil(larv_params[4] / larv_params[3]))):
                    add_larvicide(camp, start_day=larv_params[1] + (i * larv_params[3]) + days,
                                      spray_coverage=larv_params[2],
                                      box_duration=5, decay_time_constant=1, killing_effect=.827,
                                      insecticide="bti")

    else:
        add_treatment_seeking(camp, targets=[{"trigger": "NewClinicalCase", "coverage": 0.8, "agemin": 0,
                                              "agemax": 125, "seek": 0.695, "rate": 0.3},
                                             {"trigger": "NewSevereCase", "coverage": 0.8, "seek": 0.8, "rate": 0.5}],
                              drug=['Artemether', 'Lumefantrine'],
                              start_day=sim_duration - 10 * 365,
                              broadcast_event_name='Received_Treatment')
    return camp

def build_demog():
    """
    Build a demographics input file for the DTK using emod_api.
    Right now this function creates the file and returns the filename. If calling code just needs an asset that's fine.
    Also right now this function takes care of the config updates that are required as a result of specific demog settings. We do NOT want the emodpy-disease developers to have to know that. It needs to be done automatically in emod-api as much as possible.
    TBD: Pass the config (or a 'pointer' thereto) to the demog functions or to the demog class/module.

    """
    demog = Demographics.from_file(
        "/Volumes/My_Space/Work/Github/malaria-larviciding/input_files/single_node_demographics.json")

    return demog




def set_param_fn(config):
    """
    This function is a callback that is passed to emod-api.config to set parameters The Right Way.
    """
    config = malconf.set_team_defaults(config, manifest)

    config.parameters.Base_Rainfall = 150
    config.parameters.Climate_Model = "CLIMATE_CONSTANT"
    config.parameters.Enable_Disease_Mortality = 0
    config.parameters.Enable_Vector_Species_Report = 0
    config.parameters.Enable_Initial_Prevalence = 1
    config.parameters.Enable_Vector_Aging = 1
    config.parameters.Enable_Natural_Mortality = 1
    config.parameters.Demographics_Filenames = ['single_node_demographics.json']


    add_insecticide_resistance(config, manifest, insecticide_name='bti', species='funestus', #Targeting An. arabiensis
                               allele_combo=[['X', 'X']], larval_killing=0, killing=0)


    # add_insecticide_resistance(config, manifest, insecticide_name='Permethrin', species='funestus', ##resistance of funestus against bednet
    #                                allele_combo=[['X', 'X'], ['a0', 'a1']], killing=1-((1-.02)/2))  #### killing=1-((1-.443)/2) values from Pinda
    #
    # add_insecticide_resistance(config, manifest, insecticide_name='Permethrin', species='funestus', ##resistance of funestus against bednet
    #                            allele_combo=[['X', 'X'], ['a1', 'a1']], killing=.02) #### killing=.443 values from Pinda
    #
    # add_insecticide_resistance(config, manifest, insecticide_name='Permethrin', species='arabiensis', ##resistance of arabiensis against bednet
    #                            allele_combo=[['X', 'X'], ['a0', 'a1']], killing=1-((1-.11)/2)) #### killing=1-((1-.811)/2) values from Pinda
    #
    # add_insecticide_resistance(config, manifest, insecticide_name='Permethrin', species='arabiensis', ##resistance of arabiensis against bednet
    #                            allele_combo=[['X', 'X'], ['a1', 'a1']], killing=.11) #### killing=.811 values from Pinda



    add_insecticide_resistance(config, manifest, insecticide_name='Permethrin', species='funestus', ##resistance of funestus against bednet
                                   allele_combo=[['X', 'X'], ['a0', 'a1']], killing=1-((1-.811)/2))  #### killing=1-((1-.443)/2) values from Pinda

    add_insecticide_resistance(config, manifest, insecticide_name='Permethrin', species='funestus', ##resistance of funestus against bednet
                               allele_combo=[['X', 'X'], ['a1', 'a1']], killing=.811) #### killing=.443 values from Pinda

    add_insecticide_resistance(config, manifest, insecticide_name='Permethrin', species='arabiensis', ##resistance of arabiensis against bednet
                               allele_combo=[['X', 'X'], ['a0', 'a1']], killing=1-((1-.811)/2)) #### killing=1-((1-.811)/2) values from Pinda

    add_insecticide_resistance(config, manifest, insecticide_name='Permethrin', species='arabiensis', ##resistance of arabiensis against bednet
                               allele_combo=[['X', 'X'], ['a1', 'a1']], killing=.811) #### killing=.811 values from Pinda

    df = get_ento_values()

    vecconf.add_species(config, manifest, species_to_select=["funestus"])
    values = list(df['funestus'])
    vecconf.set_species_param(config, species='funestus', parameter="Habitats",
                              value=[vecconf.configure_linear_spline(manifest, max_larval_capacity=pow(10, 8),
                                                                     capacity_distribution_number_of_years=1,
                                                                     capacity_distribution_over_time={
                                                                         "Times": [0.0, 30.417, 60.833, 91.25,
                                                                                   121.667, 152.083,
                                                                                   182.5, 212.917, 243.333,
                                                                                   273.75, 304.167, 334.583],
                                                                         "Values": values})], overwrite=True)

    vecconf.add_genes_and_alleles(config, manifest, 'funestus', [('a0', .925), ('a1', .075)])
    # vecconf.add_mutation(config, manifest, 'funestus', mutate_from='a0', mutate_to='a1', probability= .00025)

    vecconf.set_species_param(config, species='funestus', parameter="Indoor_Feeding_Fraction",
                              value=0.782, overwrite=True)

    vecconf.set_species_param(config, species='funestus', parameter="Anthropophily",
                              value=0.881, overwrite=True)

    vecconf.add_species(config, manifest, species_to_select=["arabiensis"])
    values = list(df['gambiae'])
    vecconf.set_species_param(config, species='arabiensis', parameter="Habitats",
                              value=[vecconf.configure_linear_spline(manifest, max_larval_capacity=pow(10, 8),
                                                                     capacity_distribution_number_of_years=1,
                                                                     capacity_distribution_over_time={
                                                                         "Times": [0.0, 30.417, 60.833, 91.25,
                                                                                   121.667, 152.083,
                                                                                   182.5, 212.917, 243.333,
                                                                                   273.75, 304.167, 334.583],
                                                                         "Values": values})], overwrite=True)
    vecconf.add_genes_and_alleles(config, manifest, 'arabiensis', [('a0', .875), ('a1', .125)])
    # vecconf.add_mutation(config, manifest, 'arabiensis', mutate_from='a0', mutate_to='a1', probability= .00025)

    vecconf.set_species_param(config, species='arabiensis', parameter="Indoor_Feeding_Fraction",
                              value=0.631, overwrite=True)

    vecconf.set_species_param(config, species='arabiensis', parameter="Anthropophily",
                              value=0.673, overwrite=True)


    return config


def get_ento_values():
    file = '/Volumes/My_Space/Work/Github/malaria-larviciding/data_parsing/Mosquito data per month.csv'

    df = pd.read_csv(file)
    df = df[['month', 'funestus_monthly_hbr', 'gambiae_monthly_hbr']]
    df.rename(columns={'funestus_monthly_hbr': 'funestus', 'gambiae_monthly_hbr': 'gambiae'}, inplace=True)
    df['funestus'] = df['funestus'] / sum(df['funestus'])
    df['gambiae'] = df['gambiae'] / sum(df['gambiae'])

    # file = '/Volumes/My_Space/Work/Github/malaria-larviciding/data_parsing/Kaindoa_Dataset aggreagates.csv'
    #
    # df = pd.read_csv(file)
    # df = df[['Month', 'Fune_collected', 'Gamb_collected']]
    # df.rename(columns={'Fune_collected': 'funestus', 'Gamb_collected': 'gambiae'}, inplace=True)
    # df['funestus'] = df['funestus'] / sum(df['funestus'])
    # df['gambiae'] = df['gambiae'] / sum(df['gambiae'])

    return df
