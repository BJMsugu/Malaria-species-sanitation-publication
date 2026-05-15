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

df = df2[(df2['Coverage'] == 0) & (df2['Retreatment_interval'] == 7) & (df2['Retreatment_interval'] == 7) &
         (df2['Start_Day'] == 32) & (df2['Campaign duration'] == 120) & (df2['ITN_coverage'] == 0)]

df = df[(df['Time'] > (365 * 3))]

df['s_r'] = df['STATE_INFECTIOUS']/df['STATE_ADULT']

df['hbr'] = df['STATE_ADULT']/df['Population']

df['eir'] = df['s_r']*df['hbr']


df.to_csv(f'1 anopheles_mean.csv', index=False, header=True)

tags = ['Time', 'Species']

anopheles_mean = df.groupby(tags)["eir"].apply(np.mean).reset_index()
#
# anopheles_mean.to_csv(f'1 anopheles_mean.csv', index=False, header=True)

# Convert day numbers to datetime objects
anopheles_mean['date'] = pd.to_datetime('2023-01-01') + pd.to_timedelta(anopheles_mean['Time']-1, unit='D')
# Extract month names from datetime objects
anopheles_mean['month_name'] = anopheles_mean['date'].dt.strftime('%b')


# Extract the year and calculate relative year
min_year = anopheles_mean['date'].dt.year.min()
anopheles_mean['relative_year'] = anopheles_mean['date'].dt.year - min_year + 1

anopheles_mean['YearMonth'] = anopheles_mean['date'].dt.strftime('%Y%m').astype(int)

# Find unique campaign durations
species = sorted(anopheles_mean['Species'].unique())

fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(12, 3), sharex=True, sharey=True,
                         gridspec_kw={'hspace': 0.1, 'wspace': 0.05})


anopheles_mean.loc[anopheles_mean['Species'] == 'funestus', 'Species'] = "An. funestus"
anopheles_mean.loc[anopheles_mean['Species'] == 'arabiensis', 'Species'] = "An. arabiensis"


import matplotlib.dates as mdates
# Your data (assuming 'anopheles_mean' is your DataFrame)
# Replace 'x_var' and 'y_var' with your actual column names
g1 = sns.lineplot(data=anopheles_mean, x="Time", y="eir", hue='Species', linewidth=.5, ci=None)

# Set the x-axis major tick locator to display ticks at monthly intervals
plt.gca().xaxis.set_major_locator(mdates.MonthLocator())

plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%b'))
plt.xticks(rotation=90)


ax.set_xlabel('')
g1.set(yticklabels=[])  # Remove y-axis tick labels
g1.set(ylabel=None)    # Remove y-axis label
g1.tick_params(left=False)  # Remove ticks
g1.spines['left'].set_visible(False)  # Remove left y-axis line
g1.spines['right'].set_visible(False)  # Remove right y-axis line
g1.spines['top'].set_visible(False)  # Remove top border
# Retain the x-axis line
g1.spines['bottom'].set_visible(True)

# Create a new legend with the filtered handles and labels
font = {'size': 10, 'style': 'italic'}
g1.legend(title=r"$\mathbf{Species}$",  loc='upper right', prop=font)

# Add shaded area below the lines
for species in anopheles_mean['Species'].unique():
    subset_data = anopheles_mean[anopheles_mean['Species'] == species]
    plt.fill_between(subset_data["Time"], subset_data["eir"], alpha=0.2, label=species)


ax.annotate('ITNs at lower coverage (40%)', xy=(((365*3)+305), .15), xytext=(((365*3)+305), .75),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='black', linewidth=0.3, alpha = .6),
            fontsize=6, color='white', horizontalalignment='center')


ax.annotate('Larviciding starting in the rainy season', xy=(((365*4)+32), .15), xytext=(((365*4)+32), .45),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='green', linewidth=0.3, alpha = .85),
            fontsize=6, color='white', horizontalalignment='center')

# ax.hlines(y = .15, xmin = (365*4)+32, xmax = ((365*4)+32+365), color ='black', linestyles='solid', linewidth=0.3)

ax.annotate('', xy=(((365*4)+91), .25), xytext=(((365*4)+91), .45),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='green', linewidth=0.3, alpha = .85),
            fontsize=6, color='white', horizontalalignment='center')

# ax.hlines(y = .25, xmin = (365*4)+91, xmax = ((365*4)+91+365), color ='black', linestyles='solid', linewidth=0.3)


ax.annotate('Larviciding starting in the transition to dry season', xy=(((365*4)+152), .75), xytext=(((365*4)+152), 1),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='maroon', linewidth=0.3, alpha = .65),
            fontsize=6, color='white', horizontalalignment='center')

# ax.hlines(y = .75, xmin = (365*4)+152, xmax = ((365*4)+152+365), color ='black', linestyles='solid', linewidth=0.3)


ax.annotate('Larviciding in the dry season', xy=(((365*4)+213), .08), xytext=(((365*4)+213), .35),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='maroon', linewidth=0.3, alpha = .85), fontsize=6,
            color='white', horizontalalignment='center')

# ax.hlines(y = .08, xmin = (365*4)+213, xmax = ((365*4)+213+180), color ='black', linestyles='solid', linewidth=0.3)

ax.annotate('', xy=(((365*4)+274), .17), xytext=(((365*4)+274), .35),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='maroon', linewidth=0.3, alpha = .85), fontsize=6,
            color='white', horizontalalignment='center')

# ax.hlines(y = .17, xmin = (365*4)+274, xmax = ((365*4)+274+180), color ='black', linestyles='solid', linewidth=0.3)

ax.annotate('Larviciding starting in the begining of rainy season', xy=(((365*4)+335), .5), xytext=(((365*4)+335), .85),
            arrowprops=dict(facecolor='black', shrink=0.01, width=0.1, headlength=5, headwidth=3),
            bbox=dict(boxstyle='square', fc='green', linewidth=0.3, alpha = .65), fontsize=6,
            color='white', horizontalalignment='center')

# ax.hlines(y = .5, xmin = (365*4)+335, xmax = ((365*4)+335+180), color ='black', linestyles='solid', linewidth=0.3)



ax.text(.16, -.225, 'Year 1', rotation='horizontal', va='center', ha='left',
                    fontsize=10, transform=ax.transAxes, weight='bold')

ax.text(.46, -.225, 'Year 2', rotation='horizontal', va='center', ha='left',
                    fontsize=10, transform=ax.transAxes, weight='bold')

ax.text(.76, -.225, 'Year 3', rotation='horizontal', va='center', ha='left',
                    fontsize=10, transform=ax.transAxes, weight='bold')



plt.xlim(((365*3)+1), ((365*6)+2))



plt.savefig('aaa trial Fig 1. Seasonal fluctuations in malaria vector populations.svg', bbox_inches='tight')






# df.to_csv(f' Target both.csv', index=False, header=True)
