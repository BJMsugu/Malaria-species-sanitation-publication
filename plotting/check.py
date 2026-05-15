import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib.ticker import PercentFormatter
import datetime
from matplotlib.lines import Line2D
import glob
import os
from Data_processing import process_simulated_data_LSM_no_ITNs
from matplotlib.patches import Rectangle  # Import Rectangle




########################################################################################################################
# Process the eir data
short_larv_eir= pd.read_csv('/Volumes/My_Space/Work/Github/Data folder/Long data/LSM only/eir_short.csv')
short_larv_eir['larvicide'] = 'Short-lasting larvicides'

long_larv_eir = pd.read_csv('/Volumes/My_Space/Work/Github/Data folder/Long data/LSM only/eir_long.csv')
long_larv_eir['larvicide'] = 'Moderately-lasting larvicides'


eir_inc_reduction = pd.concat([short_larv_eir, long_larv_eir])


simulated_interv = pd.DataFrame()
simulated_base = pd.DataFrame()

uniq_start_Day = eir_inc_reduction['Start_Day'].unique()

for i, uniq_start in enumerate(uniq_start_Day):
    if 'Time' in eir_inc_reduction.columns:
        selecting_data = eir_inc_reduction[eir_inc_reduction['Start_Day'] == uniq_start]
        selected_data = selecting_data[(selecting_data['Time'] > ((365 * 5) + uniq_start)) &
                                       (selecting_data['Time'] <= ((365 * 6) + uniq_start))]

        selected_data = selected_data.rename(columns={'Daily EIR': 'eir_inc'})
        selected_data['outcome'] = 'Entomological inoculation rate'

    else:
        raise ValueError("Neither 'Time' nor 'Year' column found in the DataFrame.")





selected_data.to_csv(f'sim_data.csv', index=False, header=True)