import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib.ticker import PercentFormatter
import datetime
from matplotlib.lines import Line2D
import glob
import os
from Data_processing import *
from matplotlib.patches import Rectangle  # Import Rectangle


########################################################################################################################

custom_palette = ['#a2b9d3', '#3f5e7f', '#bce3c6', '#658A6E', '#fcad92', '#f77448']

interv_custom_order = ['0.4059 targeting An. arabiensis',
                       '0.81 targeting An. arabiensis',
                       '0.4059 targeting An. funestus',
                       '0.81 targeting An. funestus',
                       '0.4059 targeting Both species',
                       '0.81 targeting Both species']
########################################################################################################################
# Import data
LSM_ITNs_eir = glob.glob(os.path.join('/Volumes/My_Space/Work/Github/Data folder/Long data/LSM AND ITNs/eir_long.csv'))
LSM_ITNs_inc = glob.glob(os.path.join('/Volumes/My_Space/Work/Github/Data folder/Long data/LSM AND ITNs/incidence_long.csv'))

# LSM_ITNs_eir2 = glob.glob(os.path.join('/Users/betweljohn/Downloads/LSM_long_ITNs_ITN_Kill_diff_start/eir_long2.csv'))
# LSM_ITNs_inc2 = glob.glob(os.path.join('/Users/betweljohn/Downloads/LSM_long_ITNs_ITN_Kill_diff_start/incidence_long2.csv'))
#
# LSM_ITNs_eir3 = glob.glob(os.path.join('/Users/betweljohn/Downloads/LSM_long_ITNs_ITN_Kill_diff_start/eir_long3.csv'))
# LSM_ITNs_inc3 = glob.glob(os.path.join('/Users/betweljohn/Downloads/LSM_long_ITNs_ITN_Kill_diff_start/incidence_long3.csv'))


# # Import data
# LSM_ITNs_eir = glob.glob(os.path.join('/Users/betweljohn/Downloads/LSM_long_ITNs_ITN_Kill_fun811/eir_long.csv'))
# LSM_ITNs_inc = glob.glob(os.path.join('/Users/betweljohn/Downloads/LSM_long_ITNs_ITN_Kill_fun811/incidence_long.csv'))

########################################################################################################################
# Process the data for fig 6
eir_inc_ITNssepBase = process_data_LSM_and_ITNs_sepBase(LSM_ITNs_eir, LSM_ITNs_inc)

# Fig6_eir_inc_ITNssepBase = eir_inc_ITNssepBase[eir_inc_ITNssepBase['Campaign duration'] == 120]
# eir_inc_ITNssepBase.to_csv(f'eir_inc_ITNssepBase.csv', index=False, header=True)

########################################################################################################################
# Summarize the data and plot fig 6

# ### Summarize the eir data
tags2 = ['Baseline', 'Coverage', 'Retreatment_interval', 'Start_Day', 'Campaign duration', 'ITN_Start_Day',
         'ITN_coverage', 'Target species', 'Start date', 'ITN_coverage_species', 'outcome', 'Target_Duration']
## Annulize EIR data
eir_inc_ITNssepBase_mean = eir_inc_ITNssepBase.groupby(tags2)['Percent reduction', 'eir_inc_interv', 'eir_inc_base'].\
    apply(np.mean).reset_index()

eir_inc_ITNssepBase_mean.to_csv(f'eir_inc_ITNssepBase_mean.csv', index=False, header=True)

# Find unique campaign durations
retreatment_intervals = sorted(eir_inc_ITNssepBase['Retreatment_interval'].unique())

outcome_var = sorted(eir_inc_ITNssepBase['outcome'].unique())

start_days = eir_inc_ITNssepBase['Start date'].unique()

fig, axes = plt.subplots(nrows=len(outcome_var), ncols=len(start_days), figsize=(12, 10), sharex=True, sharey=True,
                             gridspec_kw={'hspace': 0.1, 'wspace': 0.05})

# for i, retreat in enumerate(retreatment_intervals):
for j, out in enumerate(outcome_var):
    for k, startd in enumerate(start_days):
        ax = axes[j, k]  # Access the correct subplot

        # Filter data for each campaign duration
        # eir_inc_ITNssepBase = eir_inc_ITNssepBase[eir_inc_ITNssepBase['Campaign duration'] == 120]
        subset_df2 = eir_inc_ITNssepBase[eir_inc_ITNssepBase['Start date'] == startd]
        subset_df = subset_df2[subset_df2['outcome'] == out]
        itns_larviciding = subset_df

        # 1. Multiply by 100
        subset_df['Coverage'] = (subset_df['Coverage'] * 100).round(0).astype(int)
        subset_df['Coverage'] = subset_df['Coverage'].astype(str) + '%'

        sns.barplot(data=itns_larviciding, x='Coverage', y='Percent reduction', hue='ITN_coverage_species',
                    palette=custom_palette, hue_order=interv_custom_order, alpha=.85, errwidth=.5, ax=ax)

        ## Add title to each subplot
        if j == 0:
            ax.set_title(f'Start date: {startd}', fontsize=14, weight='bold')

        # Rotate x-axis texts
        if j == len(outcome_var) - 1:
            ax.set_xticklabels(ax.get_xticklabels(), weight='bold', fontsize=14)  ##This of for bar plot
            # Format x-axis as percentage
            # ax.xaxis.set_major_formatter(PercentFormatter(xmax=1))


        else:
            plt.xticks([])  # This will hide x-axis labels for other subplots

        if k == len(start_days) - 1:
            ax.text(1.05, 0.5, f'{out}', rotation='vertical', va='center', ha='left',
                    fontsize=14, transform=ax.transAxes, weight='bold')
        else:
            ax.set_ylim(0, 1)  # Normalize y-axis
            ax.set_yticklabels(ax.get_yticklabels(), fontsize=14, weight='bold')
            ax.yaxis.set_major_formatter(PercentFormatter(xmax=1))

        ax.get_legend().remove()  # Remove individual legends
        ax.set_xlabel('')  # Remove y-axis title for each panel
        ax.set_ylabel('')

        fig.text(.05, 0.5, 'Percentage reduction', ha='center', va='center', rotation='vertical',
                 fontsize=14, weight='bold')

        fig.text(.5, 0.05, 'Larviciding coverage', ha='center', va='center', rotation='horizontal',
                 fontsize=14, weight='bold')

        # Create the first legend for the custom colors
        # Create legends within the loop
        species_legend_handles = [Rectangle((0, 0), 1, 1, color='#3f5e7f', alpha=.85, label=r'$\it{An. \ arabiensis}$'),
                                  Rectangle((0, 0), 1, 1, color='#658A6E', alpha=.85, label='$\it{An. \ funestus}$'),
                                  Rectangle((0, 0), 1, 1, color='#f77448', alpha=.85, label='Both species')]
        species_legend = axes[0, 0].legend(handles=species_legend_handles,
                                           title=r"$\mathbf{Target\ species}$",
                                           loc='upper right',
                                           bbox_to_anchor=(.95, -1.35),
                                           frameon=False)  # Optional: Remove frame

        duration_legend_handles = [Rectangle((0, 0), 1, 1, color='#D4D4D4', label='40% coverage of ITNs'),
                                   Rectangle((0, 0), 1, 1, color='#616161', label='80% coverage of ITNs')]
        duration_legend = axes[0, 0].legend(handles=duration_legend_handles,
                                            title=r"$\mathbf{Campaign\ duration}$",
                                            loc='upper right',
                                            bbox_to_anchor=(1.45, -1.35),
                                            frameon=False)  # Optional: Remove frame
        # Add legends to the first subplot
        axes[0, 0].add_artist(species_legend)
        axes[0, 0].add_artist(duration_legend)

        plt.savefig(f'Fig 6 sepBase starttimes different - Impact of Combined ITN and Larviciding Interventions.svg', bbox_inches='tight')



########################################################################################################################
# Summarize the data and plot fig 7

TargDur_custom_order = ['Both species 120',
                        'An. funestus 120',
                        'Both species 150',
                        'An. funestus 150',
                        'Both species 180',
                        'An. funestus 180']


custom_palette2 = ['#009E73', '#009E7380', '#0072B2', '#0072B280', '#f0781d', '#f0781d80']

# custom_palette2 = ['#466e50', '#C1CFC0', '#1F3B58', '#99acbf', '#823f2a', '#e0c7bf']

fig, axes = plt.subplots(nrows=len(outcome_var), ncols=len(start_days), figsize=(12, 9), sharex=True, sharey=True,
                             gridspec_kw={'hspace': 0.1, 'wspace': 0.05})

# for i, retreat in enumerate(retreatment_intervals):
for j, out in enumerate(outcome_var):
    for k, startd in enumerate(start_days):
        ax = axes[j, k]  # Access the correct subplot

        # Filter data for each campaign duration
        subset_df2 = eir_inc_ITNssepBase[eir_inc_ITNssepBase['Start date'] == startd]
        subset_df = subset_df2[subset_df2['outcome'] == out]
        itns_larviciding = subset_df
        subset_df = subset_df[subset_df['ITN_coverage'] == (.99*.41)]
        subset_df = subset_df[subset_df['Target species'] != 'An. arabiensis']

        # 1. Multiply by 100
        subset_df['Coverage'] = (subset_df['Coverage'] * 100).round(0).astype(int)
        subset_df['Coverage'] = subset_df['Coverage'].astype(str) + '%'

        # sns.barplot(data=itns_larviciding, x='Coverage', y='Percent reduction', hue='ITN_coverage_species',
        #             palette=custom_palette, hue_order=interv_custom_order, alpha=.85, errwidth=.5, ax=ax)

        sns.lineplot(data=subset_df, x='Coverage', y='Percent reduction',
                     hue='Target_Duration',
                     hue_order=TargDur_custom_order,
                     palette=custom_palette2,
                     style='Target species',  # NEW: controls line style
                     dashes={'Both species': '', 'An. funestus': (4, 2)},  # NEW: defines line styles
                     markers=False,
                     ax=ax)

        ## Add title to each subplot
        if j == 0:
            ax.set_title(f'Start date: {startd}', fontsize=14, weight='bold')

        # Rotate x-axis texts
        if j == len(outcome_var) - 1:
            ax.set_xticklabels(ax.get_xticklabels(), weight='bold', fontsize=14)  ##This of for bar plot
            # ax.xaxis.set_major_formatter(PercentFormatter(xmax=1))

        # else:
            # ax.set_xticks([])  # Remove this line
        #     ax.set_xticklabels([])  # Only hide the labels, not the ticks themselves

        if k == len(start_days) - 1:
            ax.text(1.05, 0.5, f'{out}', rotation='vertical', va='center', ha='left',
                    fontsize=14, transform=ax.transAxes, weight='bold')
        else:
            ax.set_ylim(0, 1)  # Normalize y-axis
            ax.set_yticklabels(ax.get_yticklabels(), fontsize=14, weight='bold')
            ax.yaxis.set_major_formatter(PercentFormatter(xmax=1))

        ax.get_legend().remove()  # Remove individual legends
        ax.set_xlabel('')  # Remove y-axis title for each panel
        ax.set_ylabel('')

        fig.text(.05, 0.5, 'Percentage reduction', ha='center', va='center', rotation='vertical',
                 fontsize=14, weight='bold')

        fig.text(.5, 0.05, 'Larviciding coverage', ha='center', va='center', rotation='horizontal',
                 fontsize=14, weight='bold')

        ## Create the first legend for the custom colors
        ## Create legends within the loop
        # species_legend_handles = [Rectangle((0, 0), 1, 1, color='#6B87A5', alpha=.85, label='$\it{An. \ funestus}$'),
        #                           Rectangle((0, 0), 1, 1, color='#F77448', alpha=.85, label='Both species')]
        # species_legend = axes[0, 0].legend(handles=species_legend_handles,
        #                                    title=r"$\mathbf{Target\ species}$",
        #                                    loc='upper right',
        #                                    bbox_to_anchor=(.95, -1.35),
        #                                    frameon=False)  # Optional: Remove frame
        #
        # duration_legend_handles = [Rectangle((0, 0), 1, 1, color='#E0E0E0', label='4 months'),
        #                            Rectangle((0, 0), 1, 1, color='#939393', label='5 months'),
        #                            Rectangle((0, 0), 1, 1, color='#666666', label='6 months')]
        # duration_legend = axes[0, 0].legend(handles=duration_legend_handles,
        #                                     title=r"$\mathbf{Campaign\ duration}$",
        #                                     loc='upper right',
        #                                     bbox_to_anchor=(1.45, -1.35),
        #                                     frameon=False)  # Optional: Remove frame
        # # Add legends to the first subplot
        # axes[0, 0].add_artist(species_legend)
        # axes[0, 0].add_artist(duration_legend)

        from matplotlib.lines import Line2D

        # --- Custom handles for species (style + alpha) ---
        species_handles = [
            Line2D([0], [0], color='#333333', linestyle='-', linewidth=3, alpha=1.0, label='Both species'),
            Line2D([0], [0], color='#939393', linestyle='--', linewidth=3, alpha=0.5, label=r'$\it{An.\ funestus}$')
        ]

        # --- Custom handles for duration (color) ---
        duration_handles = [
            Line2D([0], [0], color='#009E73', linestyle='-', linewidth=3, label='4 months'),
            Line2D([0], [0], color='#0072B2', linestyle='-', linewidth=3, label='5 months'),
            Line2D([0], [0], color='#f0781d', linestyle='-', linewidth=3, label='6 months')
        ]

        # --- Add legends to the top-left subplot ---
        legend1 = axes[0, 0].legend(handles=species_handles,
                                    title=r"$\mathbf{Target\ species}$",
                                    title_fontsize=15,
                                    prop={'size': 15},
                                    loc='upper right',
                                    bbox_to_anchor=(1.85, -1.45),
                                    frameon=False)

        legend2 = axes[0, 0].legend(handles=duration_handles,
                                    title=r"$\mathbf{Campaign\ duration}$",
                                    title_fontsize=15,
                                    prop={'size': 15},
                                    loc='upper right',
                                    bbox_to_anchor=(.85, -1.45),
                                    frameon=False)

        axes[0, 0].add_artist(legend1)  # Add first legend manually

        plt.savefig(f'fig 7 - Impact of Combined ITN and Larviciding Interventions.svg', bbox_inches='tight')

