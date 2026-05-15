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
import gc




########################################################################################################################
# Process the eir data
short_larv_eir = glob.glob(os.path.join('/Volumes/My_Space/Work/Github/Data folder/Long data/LSM only/eir_short.csv'))
long_larv_eir = glob.glob(os.path.join('/Volumes/My_Space/Work/Github/Data folder/Long data/LSM only/eir_long.csv'))

# Process the incidence data
short_larv_inc = glob.glob(os.path.join('/Volumes/My_Space/Work/Github/Data folder/Long data/LSM only/incidence_short.csv'))
long_larv_inc = glob.glob(os.path.join('/Volumes/My_Space/Work/Github/Data folder/Long data/LSM only/incidence_long.csv'))


# eir_reduction = process_eir_data_LSM_no_ITNs(short_larv_eir, long_larv_eir)
# del short_larv_eir, long_larv_eir
# gc.collect()

eir_inc_reduction = process_simulated_data_LSM_no_ITNs(short_larv_eir, long_larv_eir, short_larv_inc, long_larv_inc)
del short_larv_eir, long_larv_eir, short_larv_inc, long_larv_inc
gc.collect()

# eir_inc_reduction = pd.concat(eir_reduction, inc_reduction)
# del eir_reduction, inc_reduction
# gc.collect()

#### Summarize the eir data
tags2 = ['Baseline', 'Coverage', 'Retreatment_interval', 'Start_Day', 'Campaign duration', 'ITN_Start_Day',
         'ITN_coverage', 'Target species', 'larvicide', 'Start date', 'Retreatment_frequency', 'Retreatment_species',
         'outcome']
## Annulize EIR data
eir_inc_reduction_mean = eir_inc_reduction.groupby(tags2)['Percent reduction', 'eir_inc_interv', 'eir_inc_base'].\
    apply(np.mean).reset_index()


eir_inc_reduction_mean.to_csv(f'eir_inc_reduction_mean2.csv', index=False, header=True)

########################################################################################################################
##### Now plot figure 4

eir_inc_reduction4 = eir_inc_reduction[(eir_inc_reduction['Start date'] == 'Feb')] ## Select only Feb data

# Find unique larvicides and outcomes
larvicides = sorted(eir_inc_reduction4['larvicide'].unique())
outcome = eir_inc_reduction4['outcome'].unique()


# Create subplots with the number of rows equal to the number of unique campaign durations

custom_palette_line = ['#58BB43', '#377eb8', '#F25218']

# custom_palette_line = ['#377eb8', '#ff7f00', '#4daf4a']

custom_order = ['Weekly targeting An. arabiensis',
                'Weekly targeting An. funestus',
                'Weekly targeting Both species',
                'Fortnightly targeting An. arabiensis',
                'Fortnightly targeting An. funestus',
                'Fortnightly targeting Both species']

# Assuming custom_order has six elements
linestyles = ['-', '-', '-', ':', ':', ':']

fig, axes = plt.subplots(nrows=len(larvicides), ncols=len(outcome), figsize=(12, 9), sharex=True, sharey=True,
                         gridspec_kw={'hspace': 0.1, 'wspace': 0.05})

for l, larvic in enumerate(larvicides):
    for m, out in enumerate(outcome):
        ax = axes[l, m]
        # Filter data for each larvicide
        subset_df = eir_inc_reduction4[(eir_inc_reduction4['larvicide'] == larvic) &
                                      (eir_inc_reduction4['outcome'] == out)]

        for k, species in enumerate(custom_order):
            sns.lineplot(
                data=subset_df[(subset_df['Retreatment_species'] == species)],
                x='Coverage', y='Percent reduction',
                hue='Retreatment_species',
                hue_order=custom_order,
                palette=custom_palette_line,
                linewidth=1,
                style='Retreatment_frequency',  # NEW: controls line style
                dashes={'Weekly': '', 'Fortnightly': (4, 2)},  # NEW: defines line styles
                markers=False,
                ax=ax)



        # Add title to each subplot
        if m == len(outcome) - 1:
            ax.text(1.05, 0.5, f'{larvic}', rotation='vertical', va='center', ha='left',
                    fontsize=14, weight='bold', transform=ax.transAxes)

        else:
            # Normalize y-axis
            ax.set_ylim(-.05, 1.05)
            ax.set_yticklabels(ax.get_yticklabels(), weight='bold', fontsize=15)
            ax.yaxis.set_major_formatter(PercentFormatter(xmax=1))

        # Rotate x-axis texts
        if l == len(larvicides) - 1:
            # ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right', fontsize=9) ##This of for bar plot

            # Explicitly set x-axis ticks
            ax.set_xticks([0.4, 0.5, 0.6, 0.7, 0.8])
            ax.set_xticklabels(['40%', '50%', '60%', '70%', '80%'], weight='bold', fontsize=15) ##This of for line plot

            # Remove title for each row (larvicides)
            ax.set_title('')

        else:
            ax.set_xticks([])  # Hide x-axis labels for other subplots
            # Add title for each row (larvicides)
            ax.set_title(f'{out}', fontsize=15, weight='bold')

        # Remove individual legends
        ax.get_legend().remove()
        # Remove x-axis title
        ax.set_xlabel('')
        # Remove y-axis title for each panel
        ax.set_ylabel('')
        # ax.set_ylim(0, 1)

fig.text(.05, 0.5, 'Percentage reduction', ha='center', va='center', rotation='vertical',
         fontsize=16, weight='bold')

fig.text(.5, 0.05, 'Coverage of larviciding', ha='center', va='center', rotation='horizontal',
         fontsize=16, weight='bold')

# Create the first legend for the custom colors
custom_legend_item1 = Line2D([0], [0], color='#58BB43', lw=1, label=r'$\it{An. \ arabiensis}$')
custom_legend_item2 = Line2D([0], [0], color='#377eb8', lw=1, label='$\it{An. \ funestus}$')
custom_legend_item3 = Line2D([0], [0], color='#F25218', lw=1, label='Both species')

custom_legend1 = plt.legend(handles=[custom_legend_item1, custom_legend_item2, custom_legend_item3],
                            title=r"$\mathbf{Target\ species}$", loc='upper right',
                            bbox_to_anchor=(.395, 1))

# Create the second legend for the custom colors
custom_legend2_item1 = Line2D([0], [0], color='#616161', lw=1, linestyle='-', label='Weekly')
custom_legend2_item2 = Line2D([0], [0], color='#616161', lw=1, linestyle='--', label='Fortnightly')


custom_legend2 = plt.legend(handles=[custom_legend2_item1, custom_legend2_item2],
                            title=r"$\mathbf{Larviciding\ frequency}$", loc='upper right',
                            bbox_to_anchor=(.43, 0.725))

# Add the first legend back to the plot
ax.add_artist(custom_legend1)

plt.savefig(f' Fig 4. Modeled impact of a larviciding campaign.svg', bbox_inches='tight', dpi=600)





########################################################################################################################
##### Now plot figure 5

eir_inc_reduction5 = eir_inc_reduction[(eir_inc_reduction['Coverage'] == .8) &
                                       (eir_inc_reduction['Campaign duration'] == 120)&
                                       (eir_inc_reduction['larvicide'] == 'Moderately-lasting larvicides')] ## Select only Feb data

########################################################################################################################
##### Now plot

# Find unique retreatment and outcomes
outcome2 = sorted(eir_inc_reduction5['outcome'].unique())
retreatment_freq = sorted(eir_inc_reduction5['Retreatment_frequency'].unique(), reverse=True)



# Create subplots with the number of rows equal to the number of unique campaign durations
fig, axes = plt.subplots(nrows=len(retreatment_freq), ncols=len(outcome2), figsize=(13, 10), sharex=True, sharey=True,
                         gridspec_kw={'hspace': 0.1, 'wspace': 0.05})



# custom_palette2 = ['#ffdbb5', '#fc9f5d', '#9dc6c9', '#5e7d80', '#c99d9d', '#825b5b']

custom_palette2 = ["#eaac8b", "#b56576", "#355070"]
# custom_palette2 = ['#FF9900', '#218C8D', '#c93838']

custom_order = ['Fortnightly targeting An. arabiensis',
                'Weekly targeting An. arabiensis',
                'Fortnightly targeting An. funestus',
                'Weekly targeting An. funestus',
                'Fortnightly targeting Both species',
                'Weekly targeting Both species']

custom_order = ['An. arabiensis',
                'An. funestus',
                'Both species']

month_order = ['Feb', 'Apr', 'Jun', 'Aug', 'Oct', 'Dec']

for x, out in enumerate(outcome2):
    for y, retr_freq in enumerate(retreatment_freq):
        ax = axes[x, y]  # Access the correct subplot
        # ax = axes[j]  # Access the correct subplot
        # Filter data for each larvicide
        subset_df = eir_inc_reduction5[eir_inc_reduction5['outcome'] == out]
        subset_df = subset_df[subset_df['Retreatment_frequency'] == retr_freq]

        sns.barplot(data=subset_df, x='Start date', y='Percent reduction', hue='Target species',
                    palette=custom_palette2, width=0.7, errwidth=1, alpha=.85, hue_order=custom_order,
                    order=month_order, ax=ax)



        ax.set_ylim(0, 1)
        ax.set_yticklabels(ax.get_yticklabels(), fontsize=14, weight='bold')
        ax.yaxis.set_major_formatter(PercentFormatter(xmax=1))
        # Rotate x-axis texts
        ax.set_xticklabels(ax.get_xticklabels(), ha='center', weight='bold', fontsize=14)  ##This of for bar plot
        ax.set_title('')
        # ax.set_title(f'{out}', fontsize=14, weight='bold')
        ax.get_legend().remove()  # Remove individual legends
        ax.set_xlabel('')  # Remove x-axis title

        ax.set_ylabel('')  # Remove y-axis title for each panel

        ## Add title to each subplot
        if x == 0:
            ax.set_title(f'{retr_freq}', fontsize=14, weight='bold')
            # Rotate x-axis texts

        if y == len(outcome2) - 1:
            ax.text(1.05, 0.5, f'{out}', rotation='vertical', va='center', ha='left',
                    fontsize=14, transform=ax.transAxes, weight='bold')
        else:
            ax.set_ylim(0, 1)  # Normalize y-axis
            ax.set_yticklabels(ax.get_yticklabels(), fontsize=14, weight='bold')
            ax.yaxis.set_major_formatter(PercentFormatter(xmax=1))

fig.text(.05, 0.5, 'Percentage reduction', ha='center', va='center', rotation='vertical',
         fontsize=16, weight='bold')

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

# # Create the first legend for the custom colors
#
# custom_legend_item1 = Rectangle((0, 0), 1, 1, color='#fc9f5d', alpha=.85, label=r'$\it{An. \ arabiensis}$')
# custom_legend_item2 = Rectangle((0, 0), 1, 1, color='#63868a', alpha=.85, label='$\it{An. \ funestus}$')
# custom_legend_item3 = Rectangle((0, 0), 1, 1, color='#c93838', alpha=.85, label='Both species')
#
# custom_legend1 = plt.legend(handles=[custom_legend_item1, custom_legend_item2, custom_legend_item3],
#                             title=r"$\mathbf{Target\ species}$", loc='upper right',
#                             bbox_to_anchor=(-.035, -.075))
#
#
# # Create the second legend for the custom colors
# custom_legend2_item1 = Rectangle((0, 0), 1, 1, color='#D4D4D4', label='Fortnightly')
# custom_legend2_item2 = Rectangle((0, 0), 1, 1, color='#616161', label='Weekly')
#
# custom_legend2 = plt.legend(handles=[custom_legend2_item1, custom_legend2_item2],
#                             title=r"$\mathbf{Larviciding\ frequency}$", loc='upper right',
#                             bbox_to_anchor=(0.425, -.075))
#
# # Add the first legend back to the plot
# ax.add_artist(custom_legend1)


plt.savefig(f'Fig 5. The modeled impact of larviciding interventions on reducing the EIR and malaria incidence.svg',
            bbox_inches='tight')

