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

# custom_palette = ['#3f5e7f', '#658A6E', '#f77448']

custom_palette = ["#D9D9D9", "#A6A6A6", "#737373"]

interv_custom_order = ['An. arabiensis',
                       'An. funestus',
                       'Both species']
########################################################################################################################
# Import data
LSM_ITNs_eir = glob.glob(os.path.join('/Volumes/My_Space/Work/Github/Data folder/Long data/LSM AND ITNs/eir_long.csv'))
LSM_ITNs_inc = glob.glob(os.path.join('/Volumes/My_Space/Work/Github/Data folder/Long data/LSM AND ITNs/incidence_long.csv'))

########################################################################################################################
# Process the data for fig 6
eir_inc_ITNssepBase = process_data_LSM_and_ITNs_sameBase(LSM_ITNs_eir, LSM_ITNs_inc)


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

eir_inc_ITNssepBase_mean.to_csv(f'eir_inc_ITNssameBase_mean.csv', index=False, header=True)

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
        eir_inc_ITNssepBase = eir_inc_ITNssepBase[eir_inc_ITNssepBase['Campaign duration'] == 120]
        subset_df2 = eir_inc_ITNssepBase[eir_inc_ITNssepBase['Start date'] == startd]
        subset_df = subset_df2[subset_df2['outcome'] == out]
        itns_larviciding = subset_df


        itns_larviciding = itns_larviciding[itns_larviciding['ITN_coverage'] > (.99*.41)]

        # 1. Multiply by 100
        itns_larviciding['Coverage'] = (itns_larviciding['Coverage'] * 100).round(0).astype(int)
        itns_larviciding['Coverage'] = itns_larviciding['Coverage'].astype(str) + '%'

        sns.barplot(data=itns_larviciding, x='Coverage', y='Percent reduction', hue='Target species',
                    palette=custom_palette, hue_order=interv_custom_order, alpha=.85, errwidth=.5, ax=ax)

        ax.xaxis.set_major_formatter(PercentFormatter(xmax=1))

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

        # Get legend handles and labels from the last axes used
        handles, labels = ax.get_legend_handles_labels()

        legend = fig.legend(
            handles, labels,
            title="Target species",
            loc='center left',  # position on the side
            bbox_to_anchor=(.95, 0.5),
            frameon=False,
            fontsize=12,
            title_fontsize=13,
            ncol=1
        )
        plt.tight_layout(rect=[0, 0, 0.85, 1])  # leave space on right for legend

        # Make legend labels bold
        for text in legend.get_texts():
            text.set_fontweight('bold')
            text.set_fontstyle('italic')

        # Make legend title bold too
        legend.get_title().set_fontweight('bold')
        #
        plt.savefig(f'Fig 6bb 2 .41 combined impact - Impact of Combined ITN and Larviciding Interventions.svg', bbox_inches='tight')


