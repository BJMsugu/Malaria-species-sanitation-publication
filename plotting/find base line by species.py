import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib.ticker import PercentFormatter

simulated_data = pd.read_csv(
    '/Volumes/My_Space/Work/Github/Data folder/Find baseline/Find baseline 23012025_per species.csv')


## Extract data for reporting
# Create an empty list to store the filtered dataframes
filtered_data = []
# Create an empty DataFrame to store intervention data
intervention_data = pd.DataFrame()

for start, startday in enumerate(simulated_data['ITN_Start_Day'].unique()):
    if startday > 0:
        temp_interv_df = simulated_data[(simulated_data['Baseline'] == False) &
                                        (simulated_data['ITN_Start_Day'] == startday) &
                                        (simulated_data['Time'] >= (365 * 3)+startday) &
                                        (simulated_data['Time'] < (365 * 6)+startday)]

        # Define the conditions for assigning the year
        condition_1 = (temp_interv_df['Time'] >= (365 * 3) + startday) & (temp_interv_df['Time'] <= (365 * 4) + startday)
        condition_2 = (temp_interv_df['Time'] >= (365 * 4)+startday) & (temp_interv_df['Time'] < (365 * 5)+startday)
        condition_3 = (temp_interv_df['Time'] >= (365 * 5)+startday) & (temp_interv_df['Time'] < (365 * 6)+startday)

        # Create the 'year' column using if statements
        temp_interv_df['year'] = 0
        temp_interv_df.loc[condition_1, 'year'] = 1
        temp_interv_df.loc[condition_2, 'year'] = 2
        temp_interv_df.loc[condition_3, 'year'] = 3


        filtered_data.append(temp_interv_df)
        intervention_data = pd.concat([intervention_data, temp_interv_df], ignore_index=True)



intervention_data['Daily EIR'] = (intervention_data['IndoorBitesCount-Infectious']+
                                  intervention_data['OutdoorBitesCount-Infectious'])/intervention_data['Population']

# simulated_data = simulated_data[(simulated_data['Time'] >= 1520) &
#                                   (simulated_data['Time'] <= (1520+(365*1)))]
#
# # Define the conditions for assigning the year
# condition_1 = (simulated_data['Time'] >= 1520) & (simulated_data['Time'] <= 1520 + 365)
# condition_2 = (simulated_data['Time'] > 1520 + 365) & (simulated_data['Time'] <= 1520 + (365*2))
#
# # Create the 'year' column using if statements
# simulated_data['year'] = 0
# simulated_data.loc[condition_1, 'year'] = 1
# simulated_data.loc[condition_2, 'year'] = 2


simulated_data2 = intervention_data[(intervention_data['Baseline'] == False)]

########################################################################################################################
### Tags to use in summarization
tags = ['Baseline', 'Coverage', 'ITN_coverage', 'Retreatment_interval', 'Start_Day', 'ITN_Start_Day', 'Campaign duration',
         'Run_Number', 'Larval_Capacity_funestus', 'Larval_Capacity_arabiensis', 'year', 'Species']

tags2 = ['Baseline', 'Coverage', 'ITN_coverage', 'Retreatment_interval', 'Start_Day', 'ITN_Start_Day', 'Campaign duration',
         'Larval_Capacity_funestus', 'Larval_Capacity_arabiensis', 'year', 'Species']
########################################################################################################################

simulated_data3 = simulated_data2.groupby(tags)['Daily EIR'].apply(np.sum).reset_index()
simulated_data3 = simulated_data3.rename(columns={'Daily EIR': 'Annual EIR'})

simulated_data4 = simulated_data3.groupby(tags2)['Annual EIR'].apply(np.mean).reset_index()

simulated_data4.to_csv("Find baseline by species.csv")

