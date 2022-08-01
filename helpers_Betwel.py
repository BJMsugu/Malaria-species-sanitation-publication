import os
import pandas as pd
from functools import \
    partial  # for setting Run_Number. In Jonathan Future World, Run_Number is set by dtk_pre_proc based on generic param_sweep_value...
import manifest as manifest

import emod_api.demographics.Demographics as Demographics

from emodpy_malaria import malaria_config as malconf
from emodpy_malaria.interventions.treatment_seeking import add_treatment_seeking

import emod_api.campaign as camp


def update_sim_random_seed(simulation, value):
    simulation.task.config.parameters.Run_Number = value
    return {"Run_Number": value}


def update_serialize(simulation, serialization=0, sim_duration=40 * 365):
    simulation.task.config.parameters.Simulation_Duration = sim_duration
    simulation.task.config.parameters.Serialization_Time_Steps = [sim_duration]
    simulation.task.config.parameters.Serialized_Population_Reading_Type = 'NONE'
    simulation.task.config.parameters.Serialized_Population_Writing_Type = 'TIMESTEP'

    return {"Serialization": serialization}


def update_camp_type(simulation, baseline, serialize=0, sim_duration=2 * 365):

    build_camp_partial = partial(build_camp, serialize=serialize, sim_duration=sim_duration, baseline=baseline)
    simulation.task.create_campaign_from_callback(build_camp_partial)

    return {"Baseline": baseline}


def set_param_fn(config):
    """
    This function is a callback that is passed to emod-api.config to set parameters The Right Way.
    """
    config = malconf.set_team_defaults(config, manifest)
    # config = set_config.set_config(config)

    config.parameters.Base_Rainfall = 150
    config.parameters.Climate_Model = "CLIMATE_CONSTANT"
    config.parameters.Enable_Disease_Mortality = 0
    config.parameters.Enable_Vector_Species_Report = 0
    config.parameters.Enable_Initial_Prevalence = 1
    config.parameters.Enable_Vector_Aging = 1
    config.parameters.Enable_Natural_Mortality = 1
    config.parameters.Demographics_Filenames = ['single_node_demographics.json']

    return config


def build_camp(baseline=0, serialize=0, sim_duration=40 * 365):
    """
    Build a campaign input file for the DTK using emod_api.
    Right now this function creates the file and returns the filename. If calling code just needs an asset that's fine.
    """

    # This isn't desirable. Need to think about right way to provide schema (once)
    camp.set_schema(manifest.schema_file)

    add_treatment_seeking(camp, targets=[{"trigger": "NewClinicalCase", "coverage": 0.8, "agemin": 15,
                                          "agemax": 70, "seek": 0.4, "rate": 0.3},
                                         {"trigger": "NewSevereCase", "coverage": 0.8, "seek": 0.6, "rate": 0.5}],
                          drug=['Artemether', 'Lumefantrine'],
                          start_day=sim_duration - 10 * 365,
                          broadcast_event_name='Received_Treatment'
                          )

    return camp


def build_demog():
    """
    Build a demographics input file for the DTK using emod_api.
    Right now this function creates the file and returns the filename. If calling code just needs an asset that's fine.
    Also right now this function takes care of the config updates that are required as a result of specific demog settings. We do NOT want the emodpy-disease developers to have to know that. It needs to be done automatically in emod-api as much as possible.
    TBD: Pass the config (or a 'pointer' thereto) to the demog functions or to the demog class/module.

    """
    demog = Demographics.from_file(
        "D:\\Work\\Github\\malaria-larviciding\\input_files\\single_node_demographics.json")

    return demog