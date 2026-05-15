
import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

eir_incidence_data = pd.read_csv(
    "/Volumes/My_Space/Work/Github/malaria-larviciding/data/fune_resist_larvicide_incidence.csv")  # importing dataset

# eir_incidence_data = pd.read_csv(
#     "/Volumes/My_Space/Work/Github/malaria-larviciding/data/arab_resist_larvicide_incidence.csv")  # importing dataset for targeting funestus
#
# eir_incidence_data = pd.read_csv(
#     "/Volumes/My_Space/Work/Github/malaria-larviciding/data/both_susceptible_larvicide_incidence.csv")  # importing dataset for targeting both species

eir_incidence_data.sort_values(by=['Decay', 'Coverage', 'Start_Day'], inplace=True) # sort the data so everything is produced in order

eir_incidence_data['Start_Day'] = eir_incidence_data['Start_Day'].replace([0, 100, 150, 200],
                                                                          ['Baseline', 'Day 100', 'Day 150', 'Day 200'])

eir_incidence_data['Coverage'] = eir_incidence_data['Coverage'].replace([0, 0.5, 0.7, 0.9],
                                                                          ['Baseline', '50%', '70%', '90%'])

eir_incidence_data['Decay'] = eir_incidence_data['Decay'].replace([0, 7, 14, 21],
                                                                          ['Baseline', '7 days', '14 days', '21 days'])

incid_cat0 = eir_incidence_data[eir_incidence_data['Decay'] == 'Baseline']   # for the larvicide Decay of 7 days

incid_cat1 = eir_incidence_data[eir_incidence_data['Decay'] == '7 days']   # for the larvicide Decay of 7 days
incid_cat1_subcat1 = incid_cat1[incid_cat1['Coverage'] == '50%']
incid_cat1_subcat2 = incid_cat1[incid_cat1['Coverage'] == '70%']
incid_cat1_subcat3 = incid_cat1[incid_cat1['Coverage'] == '90%']

incid_cat2 = eir_incidence_data[eir_incidence_data['Decay'] == '14 days']   # for the larvicide Decay of 14 days
incid_cat2_subcat1 = incid_cat2[incid_cat2['Coverage'] == '50%']
incid_cat2_subcat2 = incid_cat2[incid_cat2['Coverage'] == '70%']
incid_cat2_subcat3 = incid_cat2[incid_cat2['Coverage'] == '90%']

incid_cat3 = eir_incidence_data[eir_incidence_data['Decay'] == '21 days']  # for the larvicide Decay of 70%
incid_cat3_subcat1 = incid_cat3[incid_cat3['Coverage'] == '50%']
incid_cat3_subcat2 = incid_cat3[incid_cat3['Coverage'] == '70%']
incid_cat3_subcat3 = incid_cat3[incid_cat3['Coverage'] == '90%']


width = 0.3  # the width of the bars

## Location of bars in the plot
first_bar = np.arange(len(incid_cat1_subcat1['Coverage']))
second_bar = [i + width for i in first_bar]
third_bar = [i + width for i in second_bar]

fig, ax = plt.subplots(1, 3)

#####Ploting incidence rate

ax[0].bar(first_bar, incid_cat1_subcat1["New Clinical Cases"], width,
          yerr=incid_cat1_subcat1["New Clinical Cases_std"])
ax[0].bar(second_bar, incid_cat1_subcat2["New Clinical Cases"], width,
          yerr=incid_cat1_subcat2["New Clinical Cases_std"])
ax[0].bar(third_bar, incid_cat1_subcat3["New Clinical Cases"], width,
          yerr=incid_cat1_subcat3["New Clinical Cases_std"])
ax[0].set_ylabel("% reduction in clinical cases",  fontweight="bold", fontsize=7)
ax[0].tick_params(axis='both', which='major', labelsize=6)
ax[0].set_title("Larvicide Decay of "+ incid_cat1.Decay.values[0], fontweight="bold", fontsize=6)


ax[1].bar(first_bar, incid_cat2_subcat1["New Clinical Cases"], width,
          yerr=incid_cat2_subcat1["New Clinical Cases_std"])
ax[1].bar(second_bar, incid_cat2_subcat2["New Clinical Cases"], width,
          yerr=incid_cat2_subcat2["New Clinical Cases_std"])
ax[1].bar(third_bar, incid_cat2_subcat3["New Clinical Cases"], width,
          yerr=incid_cat2_subcat3["New Clinical Cases_std"])
ax[1].axes.yaxis.set_ticklabels([])
ax[1].axes.yaxis.set_ticklabels([])
ax[1].set_title("Larvicide Decay of "+ incid_cat2.Decay.values[0], fontweight="bold", fontsize=6)


ax[2].bar(first_bar, incid_cat3_subcat1["New Clinical Cases"], width,
          yerr=incid_cat3_subcat1["New Clinical Cases_std"], label = incid_cat3_subcat1.Coverage.values[0])
ax[2].bar(second_bar, incid_cat3_subcat2["New Clinical Cases"], width,
          yerr=incid_cat3_subcat2["New Clinical Cases_std"], label = incid_cat3_subcat2.Coverage.values[0])
ax[2].bar(third_bar, incid_cat3_subcat3["New Clinical Cases"], width,
          yerr=incid_cat3_subcat3["New Clinical Cases_std"], label = incid_cat3_subcat3.Coverage.values[0])
ax[2].legend(title="$\\bf{Larvicide\ coverage}$", title_fontsize=6, fontsize=6)
ax[2].axes.yaxis.set_ticklabels([])
ax[2].set_title("Larvicide Decay of "+ incid_cat3.Decay.values[0], fontweight="bold", fontsize=6)


# Add some text for labels, title and custom x-axis tick labels, etc.
for subplot in ax:
    subplot.set_ylim(0, 3900)
    subplot.set_xticks(first_bar + width, incid_cat1_subcat1['Start_Day'], rotation=45, fontsize=6)

plt.savefig('1. Incidence plot Decay_Start_Day_Coverage.png', dpi=300, bbox_inches="tight")
# plt.savefig('5. Annual EIR plot targeting funestus.png', dpi=300, bbox_inches="tight")
# plt.savefig('6. Annual EIR plot targeting both species.png', dpi=300, bbox_inches="tight")


