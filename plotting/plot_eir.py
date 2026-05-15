
import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

eir_incidence_data = pd.read_csv(
    "/Volumes/My_Space/Work/Github/malaria-larviciding/data/fune_resist_larvicide_incidence.csv")  # importing dataset for targeting arabiensis

# eir_incidence_data = pd.read_csv(
#     "/Volumes/My_Space/Work/Github/malaria-larviciding/data/arab_resist_larvicide_incidence.csv")  # importing dataset for targeting funestus
#
# eir_incidence_data = pd.read_csv(
#     "/Volumes/My_Space/Work/Github/malaria-larviciding/data/both_susceptible_larvicide_incidence.csv")  # importing dataset for targeting both species
#


eir_incidence_data.sort_values(by=['Decay', 'Coverage', 'Start_Day'], inplace=True) # sort the data so everything is produced in order

eir_incidence_data['Start_Day'] = eir_incidence_data['Start_Day'].replace([0, 100, 150, 200],
                                                                          ['Baseline', 'Day 100', 'Day 150', 'Day 200'])

eir_incidence_data['Coverage'] = eir_incidence_data['Coverage'].replace([0, 0.5, 0.7, 0.9],
                                                                          ['Baseline', '50%', '70%', '90%'])

eir_incidence_data['Decay'] = eir_incidence_data['Decay'].replace([0, 7, 14, 21],
                                                                          ['Baseline', '7 days', '14 days', '21 days'])

eir_cat1 = eir_incidence_data[(eir_incidence_data['Decay'] == '7 days') | (eir_incidence_data['Decay'] == 'Baseline')]   # for the larvicide Decay of 7 days
eir_cat1_subcat0 = eir_cat1[eir_cat1['Coverage'] == 'Baseline']
eir_cat1_subcat1 = eir_cat1[eir_cat1['Coverage'] == '50%']
eir_cat1_subcat2 = eir_cat1[eir_cat1['Coverage'] == '70%']
eir_cat1_subcat3 = eir_cat1[eir_cat1['Coverage'] == '90%']

eir_cat2 = eir_incidence_data[(eir_incidence_data['Decay'] == '14 days') | (eir_incidence_data['Decay'] == 'Baseline')]   # for the larvicide Decay of 14 days
eir_cat2_subcat0 = eir_cat2[eir_cat2['Coverage'] == 'Baseline']
eir_cat2_subcat1 = eir_cat2[eir_cat2['Coverage'] == '50%']
eir_cat2_subcat2 = eir_cat2[eir_cat2['Coverage'] == '70%']
eir_cat2_subcat3 = eir_cat2[eir_cat2['Coverage'] == '90%']

eir_cat3 = eir_incidence_data[(eir_incidence_data['Decay'] == '21 days') | (eir_incidence_data['Decay'] == 'Baseline')]  # for the larvicide Decay of 70%
eir_cat3_subcat0 = eir_cat3[eir_cat3['Coverage'] == 'Baseline']
eir_cat3_subcat1 = eir_cat3[eir_cat3['Coverage'] == '50%']
eir_cat3_subcat2 = eir_cat3[eir_cat3['Coverage'] == '70%']
eir_cat3_subcat3 = eir_cat3[eir_cat3['Coverage'] == '90%']

## Location of bars in the plot

width = 0.15  # the width of the bars

first_bar = np.arange(len(eir_cat1_subcat1['Coverage']))
second_bar = [i + width for i in first_bar]
third_bar = [i + width for i in second_bar]
fourth_bar = [i + width for i in third_bar]

fig, ax = plt.subplots(1, 3)

#####Ploting incidence rate
ax[0].bar(first_bar, eir_cat1_subcat0["Annual EIR"], width,
          yerr=eir_cat1_subcat0["Annual EIR_std"])
ax[0].bar(second_bar, eir_cat1_subcat1["Annual EIR"], width,
          yerr=eir_cat1_subcat1["Annual EIR_std"])
ax[0].bar(third_bar, eir_cat1_subcat2["Annual EIR"], width,
          yerr=eir_cat1_subcat2["Annual EIR_std"])
ax[0].bar(fourth_bar, eir_cat1_subcat3["Annual EIR"], width,
          yerr=eir_cat1_subcat3["Annual EIR_std"])
ax[0].set_ylabel("Annual EIR",  fontweight="bold", fontsize=7)
ax[0].tick_params(axis='both', which='major', labelsize=6)
ax[0].set_title("Larvicide Decay of "+ eir_cat1.Decay.values[1], fontweight="bold", fontsize=6)


ax[1].bar(first_bar, eir_cat2_subcat0["Annual EIR"], width,
          yerr=eir_cat2_subcat0["Annual EIR_std"])
ax[1].bar(second_bar, eir_cat2_subcat1["Annual EIR"], width,
          yerr=eir_cat2_subcat1["Annual EIR_std"])
ax[1].bar(third_bar, eir_cat2_subcat2["Annual EIR"], width,
          yerr=eir_cat2_subcat2["Annual EIR_std"])
ax[1].bar(fourth_bar, eir_cat2_subcat3["Annual EIR"], width,
          yerr=eir_cat2_subcat3["Annual EIR_std"])
ax[1].axes.yaxis.set_ticklabels([])
ax[1].axes.yaxis.set_ticklabels([])
ax[1].set_title("Larvicide Decay of "+ eir_cat2.Decay.values[1], fontweight="bold", fontsize=6)


ax[2].bar(first_bar, eir_cat3_subcat0["Annual EIR"], width,
          yerr=eir_cat3_subcat0["Annual EIR_std"], label = eir_cat3_subcat0.Coverage.values[0])
ax[2].bar(second_bar, eir_cat3_subcat1["Annual EIR"], width,
          yerr=eir_cat3_subcat1["Annual EIR_std"], label = eir_cat3_subcat1.Coverage.values[1])
ax[2].bar(third_bar, eir_cat3_subcat2["Annual EIR"], width,
          yerr=eir_cat3_subcat2["Annual EIR_std"], label = eir_cat3_subcat2.Coverage.values[1])
ax[2].bar(fourth_bar, eir_cat3_subcat3["Annual EIR"], width,
          yerr=eir_cat3_subcat3["Annual EIR_std"], label = eir_cat3_subcat3.Coverage.values[1])
ax[2].legend(title="$\\bf{Larvicide\ coverage}$", title_fontsize=6, fontsize=6, loc='center right')
ax[2].axes.yaxis.set_ticklabels([])
ax[2].set_title("Larvicide Decay of "+ eir_cat2.Decay.values[1], fontweight="bold", fontsize=6)

# Add some text for labels, title and custom x-axis tick labels, etc.
for subplot in ax:
    subplot.set_ylim(0, 35)
    subplot.set_xticks(first_bar + width, eir_cat1_subcat1['Start_Day'], rotation=45, fontsize=6)

plt.show()

plt.savefig('4. Annual EIR plot targeting arabiensis.png', dpi=300, bbox_inches="tight")
# plt.savefig('5. Annual EIR plot targeting funestus.png', dpi=300, bbox_inches="tight")
# plt.savefig('6. Annual EIR plot targeting both species.png', dpi=300, bbox_inches="tight")