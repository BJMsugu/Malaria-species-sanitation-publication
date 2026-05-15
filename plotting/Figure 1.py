import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib.colors import Normalize
import matplotlib.font_manager as font_manager
from matplotlib.ticker import PercentFormatter
import datetime

########################################################################################################################
# Plotting eir and incidence at specific start day to see the impact against diferent vectors
########################################################################################################################

anopheles_path = '/Volumes/My_Space/Work/Github/Data folder/Seasonality of mosquitoes/Vector stats_final.csv'

df2 = pd.read_csv(anopheles_path)

df = df2[(df2['Coverage'] == 0) & (df2['Retreatment_interval'] == 14) &
         (df2['Start_Day'] == 32) & (df2['Campaign duration'] == 120) & (df2['ITN_coverage'] == (.9*0))]

df = df[(df['Time'] > (365 * 3))]


df['Daily EIR'] = (df['IndoorBitesCount-Infectious']+df['OutdoorBitesCount-Infectious'])/df['Population']

# tgss = ['Coverage', 'Retreatment_interval', 'Start_Day', 'Campaign duration', 'ITN_Start_Day', 'ITN_coverage',
#         'Run_Number', 'Time', 'Species', 'Population']
#
#
# df = df.groupby(tgss)['Daily EIR'].apply(np.sum).reset_index()

# df.to_csv(f'1 df.csv', index=False, header=True)

tags = ['Time', 'Species']

anopheles_mean = df.groupby(tags)["Daily EIR"].apply(np.mean).reset_index()

anopheles_mean.loc[anopheles_mean['Species'] == 'funestus', 'Species'] = "An. funestus"
anopheles_mean.loc[anopheles_mean['Species'] == 'arabiensis', 'Species'] = "An. arabiensis"


anopheles_mean.loc[((anopheles_mean['Time'] >= 1096) & (anopheles_mean['Time'] <= 1096+365)), 'Year'] = 1
anopheles_mean.loc[((anopheles_mean['Time'] >= 1096+365) & (anopheles_mean['Time'] <= 1096+365+365)), 'Year'] = 2
anopheles_mean.loc[((anopheles_mean['Time'] >= 1096+365+365) & (anopheles_mean['Time'] <= 1096+365+365+365)), 'Year'] = 3
anopheles_mean.loc[((anopheles_mean['Time'] >= 1096+1095) & (anopheles_mean['Time'] <= 1096+1095+365)), 'Year'] = 4
anopheles_mean.loc[((anopheles_mean['Time'] >= 1096+1095+365) & (anopheles_mean['Time'] <= 1096+1095+730)), 'Year'] = 5


# tags2 = ['Year', 'Species']
#
# anopheles_mean2 = anopheles_mean.groupby(tags2)["Daily EIR"].apply(np.sum).reset_index()
#
# anopheles_mean2.to_csv(f'1 anopheles_mean2.csv', index=False, header=True)


# Find unique campaign durations

fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(12, 4), sharex=True, sharey=True,
                         gridspec_kw={'hspace': 0.1, 'wspace': 0.05})


import matplotlib.dates as mdates
# Your data (assuming 'anopheles_mean' is your DataFrame)
# Replace 'x_var' and 'y_var' with your actual column names
g1 = sns.lineplot(data=anopheles_mean, x="Time", y="Daily EIR", hue='Species', linewidth=.5, ci=None)

# Set the x-axis major tick locator to display ticks at monthly intervals
plt.gca().xaxis.set_major_locator(mdates.MonthLocator())

plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%b'))
plt.xticks(rotation=90)


ax.set_xlabel('')
# g1.set(yticklabels=[])  # Remove y-axis tick labels
# g1.set(ylabel=None)    # Remove y-axis label
g1.tick_params(left=False)  # Remove ticks
g1.spines['left'].set_visible(False)  # Remove left y-axis line
g1.spines['right'].set_visible(False)  # Remove right y-axis line
g1.spines['top'].set_visible(False)  # Remove top border
# Retain the x-axis line
g1.spines['bottom'].set_visible(True)
# Assuming you have your plot ready as 'g1'
g1.set_ylabel('Daily EIR', fontweight='bold')
plt.setp(g1.get_yticklabels(), fontweight='bold')
plt.setp(g1.get_xticklabels(), fontweight='bold')

# Create a new legend with the filtered handles and labels
font = {'size': 13, 'style': 'italic'}
g1.legend(title=r"$\mathbf{Species}$",  loc='upper right', prop=font)

# Add shaded area below the lines
for species in anopheles_mean['Species'].unique():
    subset_data = anopheles_mean[anopheles_mean['Species'] == species]
    plt.fill_between(subset_data["Time"], subset_data["Daily EIR"], alpha=0.2, label=species)


ax.annotate('ITNs implementation', xy=(((365*3)+305), 0.025), xytext=(((365*3)+305), .125),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='black', linewidth=0.3, alpha = .6),
            fontsize=11, color='white', horizontalalignment='center')

ax.annotate('Larviciding\nin the rainy season', xy=(((365*5)+62), 0.025), xytext=(((365*5)+62), .05),
            arrowprops=dict(facecolor='black', shrink=0, width=0, headlength=0, headwidth=0),
            bbox=dict(boxstyle='square', fc='green', linewidth=0.3, alpha = .85),
            fontsize=11, color='white', horizontalalignment='center')

ax.annotate('', xy=(((365*5)+32), 0.025), xytext=(((365*5)+32), .05),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='green', linewidth=0.3, alpha = .85),
            fontsize=8, color='white', horizontalalignment='center')

# ax.hlines(y = 0.025, xmin = (365*5)+32, xmax = ((365*5)+32+365), color ='black', linestyles='solid', linewidth=0.3)

ax.annotate('', xy=(((365*5)+91), .025), xytext=(((365*5)+91), .05),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='green', linewidth=0.3, alpha = .85),
            fontsize=8, color='white', horizontalalignment='center')

# ax.hlines(y = .25, xmin = (365*5)+91, xmax = ((365*5)+91+365), color ='black', linestyles='solid', linewidth=0.3)


ax.annotate('Larviciding starts\nin the transition to\ndry season', xy=(((365*5)+152), .025), xytext=(((365*5)+152), .125),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='maroon', linewidth=0.3, alpha = .85),
            fontsize=11, color='white', horizontalalignment='center')

# ax.hlines(y = ..025, xmin = (365*5)+152, xmax = ((365*5)+152+365), color ='black', linestyles='solid', linewidth=0.3)

ax.annotate('Larviciding\nin the dry season', xy=(((365*5)+243), .025), xytext=(((365*5)+243), .09),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0, headlength=0, headwidth=0),
            bbox=dict(boxstyle='square', fc='maroon', linewidth=0.3, alpha = .85), fontsize=11,
            color='white', horizontalalignment='center')

ax.annotate('', xy=(((365*5)+213), .025), xytext=(((365*5)+213), .09),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='maroon', linewidth=0.3, alpha = .85), fontsize=8,
            color='white', horizontalalignment='center')

# ax.hlines(y = .08, xmin = (365*5)+213, xmax = ((365*5)+213+180), color ='black', linestyles='solid', linewidth=0.3)

ax.annotate('', xy=(((365*5)+274), .025), xytext=(((365*5)+274), .09),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='maroon', linewidth=0.3, alpha = .85), fontsize=8,
            color='white', horizontalalignment='center')

# ax.hlines(y = .17, xmin = (365*5)+274, xmax = ((365*5)+274+180), color ='black', linestyles='solid', linewidth=0.3)

ax.annotate('Larviciding starts\nin the begining of\nrainy season', xy=(((365*5)+335), .025), xytext=(((365*5)+335), .05),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='green', linewidth=0.3, alpha = .85), fontsize=11,
            color='white', horizontalalignment='center')

# ax.hlines(y = .5, xmin = (365*5)+335, xmax = ((365*5)+335+180), color ='black', linestyles='solid', linewidth=0.3)


ax.text(.1, -.225, 'Year 1', rotation='horizontal', va='center', ha='left',
                    fontsize=13, transform=ax.transAxes, weight='bold')

ax.text(.34, -.225, 'Year 2', rotation='horizontal', va='center', ha='left',
                    fontsize=13, transform=ax.transAxes, weight='bold')

ax.text(.58, -.225, 'Year 3', rotation='horizontal', va='center', ha='left',
                    fontsize=13, transform=ax.transAxes, weight='bold')

ax.text(.82, -.225, 'Year 4', rotation='horizontal', va='center', ha='left',
                    fontsize=13, transform=ax.transAxes, weight='bold')

plt.xlim(((365*3)+1), ((365*7)-1))

plt.savefig('Fig 1. Seasonal fluctuations in malaria vector populations.svg', bbox_inches='tight', dpi=600)