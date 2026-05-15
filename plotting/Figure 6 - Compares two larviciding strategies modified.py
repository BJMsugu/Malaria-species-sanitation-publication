import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib.colors import Normalize
import matplotlib.font_manager as font_manager
from matplotlib.ticker import PercentFormatter
import datetime
from matplotlib.patches import Rectangle  # Import Rectangle
from matplotlib.ticker import MultipleLocator
import glob
import os
########################################################################################################################
###Start with EIR data
########################################################################################################################

arab_path = '/Volumes/My_Space/Work/Github/Data folder/Long data/long residual larviciding with ITNs/arabiensis'
arab_files = glob.glob(os.path.join(arab_path, "*prevalence*.csv"))

fune_path = '/Volumes/My_Space/Work/Github/Data folder/Long data/long residual larviciding with ITNs/funestus'
fune_files = glob.glob(os.path.join(fune_path, "*prevalence*.csv"))

both_path = '/Volumes/My_Space/Work/Github/Data folder/Long data/long residual larviciding with ITNs/Both'
both_files = glob.glob(os.path.join(both_path, "*prevalence*.csv"))


arabiensis_interv = pd.DataFrame()
arabiensis_base = pd.DataFrame()

for filename in arab_files:
    df = pd.read_csv(filename, index_col=None, header=0)

    uniq_start_Day = df['Start_Day'].unique()

    for i, uniq_start in enumerate(uniq_start_Day):

        selecting_data = df[df['Start_Day'] == uniq_start]

        selected_data = selecting_data[(selecting_data['Time'] > ((365 * 4) + uniq_start)) &
                                       (selecting_data['Time'] <= ((365 * 5) + uniq_start))]

        selected_data['Target species'] = 'An. arabiensis'

        df_intervention = selected_data[(selected_data['ITN_coverage'] == .4) & (selected_data['Coverage'] > 0)]
        df_intervention['intervention'] = 'Pyrethroid and larvicides'

        df_baseline = selected_data[(selected_data['ITN_coverage'] == 0.4) & (selected_data['Coverage'] == 0)]
        df_baseline['intervention'] = 'Baseline'

        arabiensis_interv = pd.concat([arabiensis_interv, df_intervention])
        arabiensis_base = pd.concat([arabiensis_base, df_baseline])


funestus_interv = pd.DataFrame()
funestus_base = pd.DataFrame()

for filename in fune_files:
    df2 = pd.read_csv(filename, index_col=None, header=0)

    uniq_start_Day = df2['Start_Day'].unique()

    for i, uniq_start in enumerate(uniq_start_Day):
        selecting_data = df2[df2['Start_Day'] == uniq_start]

        selected_data = selecting_data[(selecting_data['Time'] > ((365 * 4) + uniq_start)) &
                                       (selecting_data['Time'] <= ((365 * 5) + uniq_start))]


        # Apply the conditions using boolean indexing
        selected_data['Target species'] = 'An. funestus'

        df2_intervention = selected_data[(selected_data['ITN_coverage'] == .4) & (selected_data['Coverage'] > 0)]
        df2_intervention['intervention'] = 'Pyrethroid and larvicides'

        df2_baseline = selected_data[(selected_data['ITN_coverage'] == 0.4) & (selected_data['Coverage'] == 0)]
        df2_baseline['intervention'] = 'Baseline'

        funestus_interv = pd.concat([funestus_interv, df2_intervention])
        funestus_base = pd.concat([funestus_base, df2_baseline])



both_interv = pd.DataFrame()
both_base = pd.DataFrame()

for filename in both_files:
    df3 = pd.read_csv(filename, index_col=None, header=0)

    uniq_start_Day = df3['Start_Day'].unique()

    for i, uniq_start in enumerate(uniq_start_Day):
        selecting_data = df3[df3['Start_Day'] == uniq_start]

        selected_data = selecting_data[(selecting_data['Time'] > ((365 * 4) + uniq_start)) &
                                       (selecting_data['Time'] <= ((365 * 5) + uniq_start))]

        selected_data['Target species'] = 'Both species'

        df3_intervention = selected_data[(selected_data['ITN_coverage'] == .4) & (selected_data['Coverage'] > 0)]
        df3_intervention['intervention'] = 'Pyrethroid and larvicides'

        df3_baseline = selected_data[(selected_data['ITN_coverage'] == 0.4) & (selected_data['Coverage'] == 0)]
        df3_baseline['intervention'] = 'Baseline'

        both_interv = pd.concat([both_interv, df3_intervention])
        both_base = pd.concat([both_base, df3_baseline])

simulated_data = pd.concat([arabiensis_interv, funestus_interv, both_interv], ignore_index=True)

simulated_data_baseline = pd.concat([arabiensis_base, funestus_base, both_base], ignore_index=True)

tags = ['Baseline', 'Coverage', 'Retreatment_interval', 'Start_Day', 'Campaign duration',
        'ITN_Start_Day', 'ITN_coverage', 'Run_Number', 'Target species', 'intervention']

annual_simulated_data = simulated_data.groupby(tags)['Daily EIR'].apply(np.sum).reset_index()
annual_simulated_data = annual_simulated_data.rename(columns={'Daily EIR': 'eir_intervention'})

annual_simulated_data_baseline = simulated_data_baseline.groupby(tags)['Daily EIR'].apply(np.sum).reset_index()
annual_simulated_data_baseline = annual_simulated_data_baseline.rename(columns={'Daily EIR': 'eir_baseline'})


########################################################################################################################

eir_reduction = pd.merge(annual_simulated_data, annual_simulated_data_baseline[['Retreatment_interval', 'Start_Day',
                                                                        'Campaign duration', 'Run_Number',
                                                                        'Target species', 'eir_baseline']],
                               on=['Retreatment_interval',  'Start_Day', 'Campaign duration', 'Run_Number',
                                   'Target species'], how='inner')

F
eir_reduction['ITN_coverage'] = (eir_reduction['ITN_coverage']*100).astype(int)

eir_reduction['eir_reduction'] = ((eir_reduction['eir_baseline'] - eir_reduction['eir_intervention'])/eir_reduction['eir_baseline'])


tgs = ['Coverage', 'Retreatment_interval', 'Start_Day', 'Campaign duration', 'ITN_Start_Day',  #variables for  #calculating annual values of EIR and incidence
       'ITN_coverage', 'Target species', 'intervention']

eir_summ = eir_reduction.groupby(tgs)['eir_baseline', 'eir_intervention', 'eir_reduction'].apply(np.mean).reset_index()  #calculate annual values of EIR

eir_summ.to_csv(f'1 eir_summ fig 6 values.csv', index=False, header=True)



# Convert day numbers to datetime
year = 2023
eir_reduction['Start date'] = eir_reduction['Start_Day'].apply(
    lambda day: (datetime.datetime(year, 1, 1) + datetime.timedelta(days=day - 1)).strftime('%b'))




eir_reduction = eir_reduction[(eir_reduction['Start date'] == 'Feb') | (eir_reduction['Start date'] == 'Aug')]

eir_reduction = eir_reduction[(eir_reduction['Campaign duration'] == 120) | (eir_reduction['Campaign duration'] == 180)]

eir_reduction = eir_reduction[(eir_reduction['Retreatment_interval'] == 14)]

eir_reduction.loc[:, 'Coverage'] = eir_reduction['Coverage']*100

eir_reduction['Coverage'] = eir_reduction['Coverage'].astype(int)

eir_reduction.loc[:, 'Coverage'] = eir_reduction['Coverage'].astype(str) + '%'


########################################################################################################################
###Then with Incidence data
########################################################################################################################

arab_path = '/Volumes/My_Space/Work/Github/Data folder/Long data/long residual larviciding with ITNs/arabiensis'
arab_files = glob.glob(os.path.join(arab_path, "*incidence*.csv"))

fune_path = '/Volumes/My_Space/Work/Github/Data folder/Long data/long residual larviciding with ITNs/funestus'
fune_files = glob.glob(os.path.join(fune_path, "*incidence*.csv"))

both_path = '/Volumes/My_Space/Work/Github/Data folder/Long data/long residual larviciding with ITNs/Both'
both_files = glob.glob(os.path.join(both_path, "*incidence*.csv"))

arabiensis_interv = pd.DataFrame()
arabiensis_base = pd.DataFrame()

for filename in arab_files:
    df = pd.read_csv(filename, index_col=None, header=0)

    selected_data = df[(df['Year']) == 4]

    selected_data['Target species'] = 'An. arabiensis'

    df_intervention = selected_data[(selected_data['ITN_coverage'] == .4) &
                                    (selected_data['Coverage'] > 0)]
    df_intervention['intervention'] = 'Pyrethroid and larvicides'

    df_baseline = selected_data[(selected_data['ITN_coverage'] == 0.4) &
                                       (selected_data['Coverage'] == 0)]
    df_baseline['intervention'] = 'Baseline'

    arabiensis_interv = pd.concat([arabiensis_interv, df_intervention])
    arabiensis_base = pd.concat([arabiensis_base, df_baseline])



funestus_interv = pd.DataFrame()
funestus_base = pd.DataFrame()

for filename in fune_files:
    df2 = pd.read_csv(filename, index_col=None, header=0)

    selected_data = df2[(df2['Year']) == 4]

    selected_data['Target species'] = 'An. funestus'

    df2_intervention = selected_data[(selected_data['ITN_coverage'] == .4) &
                                    (selected_data['Coverage'] > 0)]
    df2_intervention['intervention'] = 'Pyrethroid 40 and larvicides'

    df2_baseline = selected_data[(selected_data['ITN_coverage'] == 0.4) &
                                       (selected_data['Coverage'] == 0)]
    df2_baseline['intervention'] = 'Baseline'

    funestus_interv = pd.concat([funestus_interv, df2_intervention])
    funestus_base = pd.concat([funestus_base, df2_baseline])



both_interv = pd.DataFrame()
both_base = pd.DataFrame()

for filename in both_files:
    df3 = pd.read_csv(filename, index_col=None, header=0)

    selected_data = df3[(df3['Year']) == 4]

    selected_data['Target species'] = 'Both species'

    df3_intervention = selected_data[(selected_data['ITN_coverage'] == .4) &
                                    (selected_data['Coverage'] > 0)]
    df3_intervention['intervention'] = 'Pyrethroid 40 and larvicides'

    df3_baseline = selected_data[(selected_data['ITN_coverage'] == 0.4) &
                                       (selected_data['Coverage'] == 0)]
    df3_baseline['intervention'] = 'Baseline'

    both_interv = pd.concat([both_interv, df3_intervention])
    both_base = pd.concat([both_base, df3_baseline])

simulated_data = pd.concat([arabiensis_interv, funestus_interv, both_interv], ignore_index=True)

simulated_data_baseline = pd.concat([arabiensis_base, funestus_base, both_base], ignore_index=True)

simulated_data = simulated_data.rename(columns={'5': 'inc_intervention'})

simulated_data_baseline = simulated_data_baseline.rename(columns={'5': 'inc_baseline'})
########################################################################################################################
# eir_reduction = pd.merge(annual_simulated_data, annual_simulated_data_baseline,
#                                  on=['Retreatment_interval',  'Start_Day', 'Campaign duration', 'ITN_Start_Day',
#                                      'Run_Number', 'Target species'], how='inner')

inc_reduction = pd.merge(simulated_data, simulated_data_baseline[['Retreatment_interval', 'Start_Day',
                                                                  'Campaign duration', 'Run_Number',
                                                                  'Target species', 'inc_baseline']],
                         on=['Retreatment_interval',  'Start_Day', 'Campaign duration', 'Run_Number',
                             'Target species'], how='inner')

inc_reduction['ITN_coverage'] = (inc_reduction['ITN_coverage']*100).astype(int)

inc_reduction['inc_reduction'] = ((inc_reduction['inc_baseline'] - inc_reduction['inc_intervention'])/inc_reduction['inc_baseline'])


# inc_summ = inc_reduction.groupby(tgs)['inc_baseline', 'inc_intervention', 'inc_reduction'].apply(np.mean).reset_index() #calculate annual values of incidence
#
# inc_summ.to_csv(f'1 inc_summ fig 6 values.csv', index=False, header=True)
#


# Convert day numbers to datetime
year = 2023
inc_reduction['Start date'] = inc_reduction['Start_Day'].apply(
    lambda day: (datetime.datetime(year, 1, 1) + datetime.timedelta(days=day - 1)).strftime('%b'))

inc_reduction = inc_reduction[(inc_reduction['Start date'] == 'Feb') | (inc_reduction['Start date'] == 'Aug')]

inc_reduction = inc_reduction[(inc_reduction['Campaign duration'] == 120) | (inc_reduction['Campaign duration'] == 180)]

inc_reduction = inc_reduction[(inc_reduction['Retreatment_interval'] == 14)]

inc_reduction.loc[:, 'Coverage'] = inc_reduction['Coverage']*100

inc_reduction['Coverage'] = inc_reduction['Coverage'].astype(int)

inc_reduction.loc[:, 'Coverage'] = inc_reduction['Coverage'].astype(str) + '%'









########################################################################################################################
###Concartenate EIR and Incidence data for plotting
########################################################################################################################

eir_reduction_2 = eir_reduction [["Coverage", "Retreatment_interval", "Start date", "Campaign duration", "ITN_Start_Day",
                                   "ITN_coverage", "Run_Number", "Target species", "intervention", "eir_reduction"]]

eir_reduction_2 = eir_reduction.rename(columns={'eir_reduction': 'reduction'})

eir_reduction_2['outcome'] = 'Entomological inoculation rate'


inc_reduction_2 = inc_reduction [["Coverage", "Retreatment_interval", "Start date", "Campaign duration", "ITN_Start_Day",
                                   "ITN_coverage", "Run_Number", "Target species", "intervention", "inc_reduction"]]


inc_reduction_2 = inc_reduction_2.rename(columns={'inc_reduction': 'reduction'})

inc_reduction_2['outcome'] = 'Under-fives incidence'


eir_inc_reduction = pd.concat([eir_reduction_2, inc_reduction_2])


eir_inc_reduction.loc[:, 'Duration_species'] = eir_inc_reduction['Campaign duration'].astype(str) + \
                                              ' targeting ' + eir_inc_reduction['Target species'].astype(str)



# eir_inc_reduction.to_csv(f'fig 7 & 8 eir_inc_reduction.csv', index=False, header=True)



interv_custom_order = ['120 targeting An. arabiensis',
                       '180 targeting An. arabiensis',
                       '120 targeting An. funestus',
                       '180 targeting An. funestus',
                       '120 targeting Both species',
                       '180 targeting Both species']


# Find unique campaign durations
retreatment_intervals = sorted(eir_inc_reduction['Retreatment_interval'].unique())

outcome_var = sorted(eir_inc_reduction['outcome'].unique())

start_days = eir_inc_reduction['Start date'].unique()

# custom_palette = ["#a1c781", "#002f47", "#99403f"]


custom_palette = ['#a2b9d3', '#3f5e7f', '#bce3c6', '#658A6E', '#fcad92', '#f77448']

fig, axes = plt.subplots(nrows=len(outcome_var), ncols=len(start_days), figsize=(12, 10), sharex=True, sharey=True,
                         gridspec_kw={'hspace': 0.1, 'wspace': 0.05})

# for i, retreat in enumerate(retreatment_intervals):
for j, out in enumerate(outcome_var):
    for k, startd in enumerate(start_days):
        # ax = fig.add_subplot(len(campaign_durations), len(start_days), j * len(start_days) + i + 1)
        ax = axes[j, k]  # Access the correct subplot

        # Filter data for each campaign duration
        # subset_df3 = eir_inc_reduction[eir_inc_reduction['Retreatment_interval'] == retreat]
        subset_df2 = eir_inc_reduction[eir_inc_reduction['Start date'] == startd]
        subset_df = subset_df2[subset_df2['outcome'] == out]
        itns_larviciding = subset_df

        sns.barplot(data=itns_larviciding, x='Coverage', y='reduction', hue='Duration_species',
                    palette=custom_palette, hue_order=interv_custom_order, alpha=.85, errwidth=.5, ax=ax)

        ## Add title to each subplot
        if j == 0:
            ax.set_title(f'Start date: {startd}', fontsize=14, weight='bold')

        # Rotate x-axis texts
        if j == len(outcome_var) - 1:
            ax.set_xticklabels(ax.get_xticklabels(), weight='bold', fontsize=14)  ##This of for bar plot


            # ax.xaxis.set_major_formatter(PercentFormatter(xmax=1))
        else:
            plt.xticks([])  # This will hide x-axis labels for other subplots

        if k == len(start_days) - 1:
            ax.text(1.05, 0.5, f'{out}', rotation='vertical', va='center', ha='left',
                    fontsize=14, transform=ax.transAxes, weight='bold')

        else:
            # Normalize y-axis
            ax.set_ylim(0, 1)
            ax.set_yticklabels(ax.get_yticklabels(), fontsize=14, weight='bold')
            ax.yaxis.set_major_formatter(PercentFormatter(xmax=1))

        # Remove individual legends
        ax.get_legend().remove()
        ax.set_xlabel('')
        # Remove y-axis title for each panel
        ax.set_ylabel('')


fig.text(.05, 0.5, 'Percentage reduction in EIR', ha='center', va='center', rotation='vertical',
         fontsize=16, weight='bold')


# # Get handles and labels from the last subplot
# handles, labels = ax.get_legend_handles_labels()
#
# # Filter out the legend entries you want to remove
# filtered_handles = [h for h, l in zip(handles, labels)]
# filtered_labels = [l for l in labels]
#
# # Remove the undesired parts from the labels
# cleaned_labels = [l.replace(" every 7", "").replace(" every 14", "") for l in filtered_labels]
#
# # Create a new legend with the cleaned labels
# # Create a new legend with the cleaned labels
# font = {'size': 12, 'style': 'italic'}
# legend = fig.legend(filtered_handles, cleaned_labels, title="Larviciding target species", title_fontsize=12,
#                     loc='upper right', prop=font, bbox_to_anchor=(.9, .85))
# legend.get_title().set_fontweight('bold')
#


# Create the first legend for the custom colors

custom_legend_item1 = Rectangle((0, 0), 1, 1, color='#3f5e7f', alpha=.85, label=r'$\it{An. \ arabiensis}$')
custom_legend_item2 = Rectangle((0, 0), 1, 1, color='#658A6E', alpha=.85, label='$\it{An. \ funestus}$')
custom_legend_item3 = Rectangle((0, 0), 1, 1, color='#f77448', alpha=.85, label='Both species')

custom_legend1 = plt.legend(handles=[custom_legend_item1, custom_legend_item2, custom_legend_item3],
                            title=r"$\mathbf{Target\ species}$", loc='upper right',
                            bbox_to_anchor=(.37, 2.1))


# Create the second legend for the custom colors
custom_legend2_item1 = Rectangle((0, 0), 1, 1, color='#D4D4D4', label='120 days')
custom_legend2_item2 = Rectangle((0, 0), 1, 1, color='#616161', label='180 days')

custom_legend2 = plt.legend(handles=[custom_legend2_item1, custom_legend2_item2],
                            title=r"$\mathbf{Campaign\ duration}$", loc='upper right',
                            bbox_to_anchor=(.3825, 1.85))

# Add the first legend back to the plot
ax.add_artist(custom_legend1)

plt.savefig(f' Fig 6. Impact of Combined ITN and Larviciding Interventions.svg', bbox_inches='tight')
