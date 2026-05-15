import pandas as pd  # calling pandas library
import numpy as np
import datetime
import gc

########################################################################################################################
###Start by creating the function for processing the data
########################################################################################################################
def process_simulated_data_LSM_no_ITNs(*args):
    """
    Processes simulation data from multiple lists of filenames.

    Args:
        *args: Variable number of arguments, each a list of filenames.

    Returns:
        tuple: A tuple containing multiple DataFrames:
            - simulated_interv: DataFrame for intervention scenarios.
            - simulated_base: DataFrame for baseline scenarios.
    """

    simulated_interv = pd.DataFrame()
    simulated_base = pd.DataFrame()

    for sim_list in args:
        for filename in sim_list:
            # Read the file
            df = pd.read_csv(filename, index_col=None, header=0)

            # Determine larvicide type based on filename
            larvicide_type = 'Short-lasting larvicides' if 'short' in filename else 'Moderately-lasting larvicides'
            df['larvicide'] = larvicide_type

            uniq_start_Day = df['Start_Day'].unique()
            for i, uniq_start in enumerate(uniq_start_Day):

                if 'Time' in df.columns:
                    uniq_start_Day = df['Start_Day'].unique()
                    selected_data = df[df['Start_Day'] == uniq_start]
                    selected_data = selected_data[(selected_data['Time'] > ((365 * 5) + uniq_start)) &
                                                  (selected_data['Time'] <= ((365 * 6) + uniq_start))]

                    #### Summarize the eir data
                    tags = ['Baseline', 'Coverage', 'Retreatment_interval', 'Start_Day', 'Campaign duration',
                            'ITN_Start_Day', 'ITN_coverage', 'Run_Number', 'Target species', 'larvicide']
                    ## Annulize EIR data
                    selected_data = selected_data.groupby(tags)['Daily EIR'].apply(np.sum).reset_index()
                    selected_data = selected_data.rename(columns={'Daily EIR': 'eir_inc'})
                    selected_data['outcome'] = 'Entomological inoculation rate'

                elif 'Year' in df.columns:
                    selected_data = df[df['Start_Day'] == uniq_start]
                    selected_data = selected_data[selected_data['Year'] == 5]
                    selected_data = selected_data.rename(columns={'5': 'eir_inc'})
                    selected_data['outcome'] = 'Under-fives incidence'

                else:
                    raise ValueError("Neither 'Time' nor 'Year' column found in the DataFrame.")

                df_intervention = selected_data[(selected_data['Coverage'] > 0)]
                df_intervention = df_intervention.rename(columns={'eir_inc': 'eir_inc_interv'})
                simulated_interv = pd.concat([simulated_interv, df_intervention])

                df_baseline = selected_data[(selected_data['ITN_coverage'] == 0) & (selected_data['Coverage'] == 0)]
                df_baseline = df_baseline.rename(columns={'eir_inc': 'eir_inc_base'})
                simulated_base = pd.concat([simulated_base, df_baseline])

                simulated_base = simulated_base[['Baseline', 'Coverage', 'Retreatment_interval', 'Start_Day',
                                                 'Campaign duration', 'ITN_Start_Day', 'ITN_coverage', 'Run_Number',
                                                 'Target species', 'larvicide', 'outcome', 'eir_inc_base']]

    ## Combine intervention and baseline data to calculate recuction
    sim_data = pd.merge(simulated_interv, simulated_base[['Retreatment_interval', 'Start_Day', 'Campaign duration',
                                                          'Run_Number', 'Target species', 'larvicide', 'outcome',
                                                          'eir_inc_base']],
                        on=['Retreatment_interval', 'Start_Day', 'Campaign duration',
                            'Run_Number', 'Target species', 'larvicide', 'outcome'],
                        how='inner')  ## Merge intervention and baseline data


    #### Find reductions
    sim_data['Percent reduction'] = ((sim_data['eir_inc_base'] - sim_data['eir_inc_interv']) / sim_data['eir_inc_base'])

    year = 2023
    sim_data['Start date'] = sim_data['Start_Day'].apply(
        lambda day: (datetime.datetime(year, 1, 1) + datetime.timedelta(days=day - 1)).strftime('%b'))

    sim_data.loc[sim_data['Retreatment_interval'] == 7, 'Retreatment_frequency'] = "Weekly"
    sim_data.loc[sim_data['Retreatment_interval'] == 14, 'Retreatment_frequency'] = "Fortnightly"
    sim_data.loc[:, 'Retreatment_species'] = sim_data['Retreatment_frequency'].astype(str) + " targeting " + \
                                                sim_data['Target species'].astype(str)

    del df, selected_data, df_intervention, simulated_interv, df_baseline, simulated_base
    gc.collect()

    return sim_data


def process_data_LSM_and_ITNs_sepBase(*args):
    """
    Processes simulation data from multiple lists of filenames.

    Args:
        *args: Variable number of arguments, each a list of filenames.

    Returns:
        tuple: A tuple containing multiple DataFrames:
            - simulated_interv: DataFrame for intervention scenarios.
            - simulated_base: DataFrame for baseline scenarios.
    """

    simulated_interv = pd.DataFrame()
    simulated_base = pd.DataFrame()

    for sim_list in args:
        for filename in sim_list:
            # Read the file
            df = pd.read_csv(filename, index_col=None, header=0)

            uniq_start_Day = df['Start_Day'].unique()

            for i, uniq_start in enumerate(uniq_start_Day):

                if 'Time' in df.columns:
                    selected_data = df[df['Start_Day'] == uniq_start]
                    selected_data = selected_data[(selected_data['Time'] > ((365 * 5) + uniq_start)) &
                                                    (selected_data['Time'] <= ((365 * 6) + uniq_start))]

                    #### Summarize the eir data
                    tags = ['Baseline', 'Coverage', 'Retreatment_interval', 'Start_Day', 'Campaign duration',
                            'ITN_Start_Day', 'ITN_coverage', 'Run_Number', 'Target species']
                    ## Annulize EIR data
                    selected_data = selected_data.groupby(tags)['Daily EIR'].apply(np.sum).reset_index()
                    selected_data = selected_data.rename(columns={'Daily EIR': 'eir_inc'})
                    selected_data['outcome'] = 'Entomological inoculation rate'

                elif 'Year' in df.columns:
                    selected_data = df[df['Start_Day'] == uniq_start]
                    selected_data = selected_data[selected_data['Year'] == 5]
                    selected_data = selected_data.rename(columns={'5': 'eir_inc'})
                    selected_data['outcome'] = 'Under-fives incidence'

                else:
                    raise ValueError("Neither 'Time' nor 'Year' column found in the DataFrame.")

                df_intervention = selected_data[(selected_data['ITN_coverage'] > 0) & (selected_data['Coverage'] > 0)]
                df_intervention = df_intervention.rename(columns={'eir_inc': 'eir_inc_interv'})
                simulated_interv = pd.concat([simulated_interv, df_intervention])

                simulated_interv = simulated_interv[['Baseline', 'Coverage', 'Retreatment_interval', 'Start_Day',
                                                     'Campaign duration', 'ITN_Start_Day', 'ITN_coverage', 'Run_Number',
                                                     'Target species', 'outcome', 'eir_inc_interv']]

                df_baseline = selected_data[(selected_data['ITN_coverage'] > 0) & (selected_data['Coverage'] == 0)]
                df_baseline = df_baseline.rename(columns={'eir_inc': 'eir_inc_base'})
                simulated_base = pd.concat([simulated_base, df_baseline])

                simulated_base = simulated_base[['Baseline', 'Coverage', 'Retreatment_interval', 'Start_Day',
                                                 'Campaign duration', 'ITN_Start_Day', 'ITN_coverage', 'Run_Number',
                                                 'Target species', 'outcome', 'eir_inc_base']]

    ## Combine intervention and baseline data to calculate recuction
    sim_data = pd.merge(simulated_interv, simulated_base[['Retreatment_interval', 'Start_Day',
                                                          'Campaign duration', 'ITN_Start_Day', 'ITN_coverage',
                                                          'Run_Number', 'Target species',  'outcome', 'eir_inc_base']],
                        on=['Retreatment_interval', 'Start_Day', 'Campaign duration', 'ITN_Start_Day',
                            'ITN_coverage', 'Run_Number', 'Target species',  'outcome'], how='inner')  ## Merge intervention and baseline data


    #### Find reductions
    sim_data['Percent reduction'] = ((sim_data['eir_inc_base'] - sim_data['eir_inc_interv']) / sim_data['eir_inc_base'])

    year = 2023
    sim_data['Start date'] = sim_data['Start_Day'].apply(
        lambda day: (datetime.datetime(year, 1, 1) + datetime.timedelta(days=day - 1)).strftime('%b'))

    sim_data.loc[:, 'Duration_species'] = sim_data['Campaign duration'].astype(str) + \
                                          ' targeting ' + sim_data['Target species'].astype(str)

    sim_data.loc[:, 'ITN_coverage_species'] = sim_data['ITN_coverage'].astype(str) + \
                                          ' targeting ' + sim_data['Target species'].astype(str)

    sim_data.loc[:, 'Target_Duration'] = sim_data['Target species'].astype(str) + ' '+\
                                         sim_data['Campaign duration'].astype(str)

    sim_data.loc[:, 'Target_Coverage'] = sim_data['Target species'].astype(str) + ' '+\
                                         sim_data['Coverage'].astype(str)

    del df, selected_data, df_intervention, simulated_interv, df_baseline, simulated_base
    gc.collect()

    return sim_data






def process_data_LSM_and_ITNs_sameBase(*args):
    """
    Processes simulation data from multiple lists of filenames.

    Args:
        *args: Variable number of arguments, each a list of filenames.

    Returns:
        tuple: A tuple containing multiple DataFrames:
            - simulated_interv: DataFrame for intervention scenarios.
            - simulated_base: DataFrame for baseline scenarios.
    """

    simulated_interv = pd.DataFrame()
    simulated_base = pd.DataFrame()

    for sim_list in args:
        for filename in sim_list:
            # Read the file
            df = pd.read_csv(filename, index_col=None, header=0)

            uniq_start_Day = df['Start_Day'].unique()

            for i, uniq_start in enumerate(uniq_start_Day):

                if 'Time' in df.columns:
                    selected_data = df[df['Start_Day'] == uniq_start]
                    selected_data = selected_data[(selected_data['Time'] > ((365 * 5) + uniq_start)) &
                                                    (selected_data['Time'] <= ((365 * 6) + uniq_start))]

                    #### Summarize the eir data
                    tags = ['Baseline', 'Coverage', 'Retreatment_interval', 'Start_Day', 'Campaign duration',
                            'ITN_Start_Day', 'ITN_coverage', 'Run_Number', 'Target species']
                    ## Annulize EIR data
                    selected_data = selected_data.groupby(tags)['Daily EIR'].apply(np.sum).reset_index()
                    selected_data = selected_data.rename(columns={'Daily EIR': 'eir_inc'})
                    selected_data['outcome'] = 'Entomological inoculation rate'

                elif 'Year' in df.columns:
                    selected_data = df[df['Start_Day'] == uniq_start]
                    selected_data = selected_data[selected_data['Year'] == 5]
                    selected_data = selected_data.rename(columns={'5': 'eir_inc'})
                    selected_data['outcome'] = 'Under-fives incidence'

                else:
                    raise ValueError("Neither 'Time' nor 'Year' column found in the DataFrame.")

                df_intervention = selected_data[(selected_data['ITN_coverage'] > 0) &
                                                (selected_data['Coverage'] >= 0)]
                df_intervention = df_intervention.rename(columns={'eir_inc': 'eir_inc_interv'})
                simulated_interv = pd.concat([simulated_interv, df_intervention])

                simulated_interv = simulated_interv[['Baseline', 'Coverage', 'Retreatment_interval', 'Start_Day',
                                                     'Campaign duration', 'ITN_Start_Day', 'ITN_coverage', 'Run_Number',
                                                     'Target species', 'outcome', 'eir_inc_interv']]

                df_baseline = selected_data[(selected_data['ITN_coverage'] == (.99*.41)) &
                                            (selected_data['Coverage'] == 0)]
                df_baseline = df_baseline.rename(columns={'eir_inc': 'eir_inc_base'})
                simulated_base = pd.concat([simulated_base, df_baseline])

                simulated_base = simulated_base[['Baseline', 'Coverage', 'Retreatment_interval', 'Start_Day',
                                                 'Campaign duration', 'ITN_Start_Day', 'ITN_coverage', 'Run_Number',
                                                 'Target species', 'outcome', 'eir_inc_base']]
                simulated_base = simulated_base.rename(columns={'ITN_coverage': 'baseline_ITN_coverage'})

    ## Combine intervention and baseline data to calculate recuction
    sim_data = pd.merge(simulated_interv, simulated_base[['Retreatment_interval', 'Start_Day',
                                                          'Campaign duration', 'ITN_Start_Day', 'baseline_ITN_coverage',
                                                          'Run_Number', 'Target species',  'outcome', 'eir_inc_base']],
                        on=['Retreatment_interval', 'Start_Day', 'Campaign duration', 'ITN_Start_Day',
                            'Run_Number', 'Target species',  'outcome'], how='inner')  ## Merge intervention and baseline data


    #### Find reductions
    sim_data['Percent reduction'] = ((sim_data['eir_inc_base'] - sim_data['eir_inc_interv']) / sim_data['eir_inc_base'])

    year = 2023
    sim_data['Start date'] = sim_data['Start_Day'].apply(
        lambda day: (datetime.datetime(year, 1, 1) + datetime.timedelta(days=day - 1)).strftime('%b'))

    sim_data.loc[:, 'Duration_species'] = sim_data['Campaign duration'].astype(str) + \
                                          ' targeting ' + sim_data['Target species'].astype(str)

    sim_data.loc[:, 'ITN_coverage_species'] = sim_data['ITN_coverage'].astype(str) + \
                                          ' targeting ' + sim_data['Target species'].astype(str)

    sim_data.loc[:, 'Target_Duration'] = sim_data['Target species'].astype(str) + ' '+\
                                         sim_data['Campaign duration'].astype(str)

    sim_data.loc[:, 'Target_Coverage'] = sim_data['Target species'].astype(str) + ' '+\
                                         sim_data['Coverage'].astype(str)

    del df, selected_data, df_intervention, simulated_interv, df_baseline, simulated_base
    gc.collect()

    return sim_data
