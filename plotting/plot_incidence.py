from pickle import TRUE

import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
import numpy as np

# Data for Intervention targeting An. arabiensis alone
incind_data_full = pd.read_csv(
"/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_incidence_target_arab_full.csv")  # importing dataset

# # Intervention targeting An. funestus alone
# incind_data_full = pd.read_csv(
#     "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_incidence_target_fune_full.csv")  # importing dataset for targeting funestus

# # Intervention targeting both An. funestus and An. arabiensis
# incind_data_full = pd.read_csv(
#     "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_incidence_target_both_full.csv")  # importing dataset for targeting both species

incid_base = incind_data_full[incind_data_full['Coverage'] == 0]
incid_base = incid_base.rename(columns = {"New Clinical Cases": "New Clinical Cases_baseline"})
incid_interv = incind_data_full[incind_data_full['Coverage'] > 0]
incid_interv = pd.merge(incid_interv, incid_base[['New Clinical Cases_baseline', 'Run_Number']], on='Run_Number', how='left')
incid_interv['incidence_reduction'] = ((incid_interv['New Clinical Cases_baseline'] - incid_interv['New Clinical Cases'])
                                               / incid_interv['New Clinical Cases_baseline'])*100
eir_incidence_data = incid_interv.groupby(["Coverage", "Decay", "Start_Day"])['incidence_reduction'].apply(np.mean).reset_index()
eir_incidence_data['incidence_reduction_std'] = list(incid_interv.groupby(["Coverage", "Decay", "Start_Day"])['incidence_reduction'].apply(np.std))

eir_incidence_data.sort_values(by=['Decay', 'Coverage', 'Start_Day'], inplace=True) # sort the data so everything is produced in order

eir_incidence_data['Start_Day'] = eir_incidence_data['Start_Day'].replace([0, 100, 150, 200],
                                                                          ['Baseline', 'Day 100', 'Day 150', 'Day 200'])

eir_incidence_data['Coverage'] = eir_incidence_data['Coverage'].replace([0, 0.5, 0.7, 0.9],
                                                                          ['Baseline', '50%', '70%', '90%'])

eir_incidence_data['Decay'] = eir_incidence_data['Decay'].replace([0, 7, 14, 21],
                                                                          ['Baseline', '7 days', '14 days', '21 days'])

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


#Bar colours
color1 = ["#ccd5da"]
color2 = ["#99abb5"]
color3 = ["#668290"]


width = 0.3  # the width of the bars

## Location of bars in the plot
first_bar = np.arange(len(incid_cat1_subcat1['Coverage']))
second_bar = [i + width for i in first_bar]
third_bar = [i + width for i in second_bar]

fig, ax = plt.subplots(1, 3)

#####Ploting incidence rate

ax[0].bar(first_bar, incid_cat1_subcat1["incidence_reduction"], width, color=color1,
          yerr=incid_cat1_subcat1["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].bar(second_bar, incid_cat1_subcat2["incidence_reduction"], width, color=color2,
          yerr=incid_cat1_subcat2["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].bar(third_bar, incid_cat1_subcat3["incidence_reduction"], width, color=color3,
          yerr=incid_cat1_subcat3["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].set_ylabel("Reduction in clinical cases",  fontweight="bold", fontsize=7)
ax[0].tick_params(axis='both', which='major', labelsize=7)
ax[0].set_title("Larvicide Decay of "+ incid_cat1.Decay.values[0], fontweight="bold", fontsize=6)
ax[0].yaxis.set_major_formatter(mtick.PercentFormatter())


ax[1].bar(first_bar, incid_cat2_subcat1["incidence_reduction"], width, color=color1,
          yerr=incid_cat2_subcat1["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].bar(second_bar, incid_cat2_subcat2["incidence_reduction"], width, color=color2,
          yerr=incid_cat2_subcat2["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].bar(third_bar, incid_cat2_subcat3["incidence_reduction"], width, color=color3,
          yerr=incid_cat2_subcat3["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].axes.yaxis.set_ticklabels([])
ax[1].tick_params(axis='y', which='both', length=0)
ax[1].set_title("Larvicide Decay of "+ incid_cat2.Decay.values[0], fontweight="bold", fontsize=6)


ax[2].bar(first_bar, incid_cat3_subcat1["incidence_reduction"], width, color=color1,
          yerr=incid_cat3_subcat1["incidence_reduction_std"], label = incid_cat3_subcat1.Coverage.values[0],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].bar(second_bar, incid_cat3_subcat2["incidence_reduction"], width, color=color2,
          yerr=incid_cat3_subcat2["incidence_reduction_std"], label = incid_cat3_subcat2.Coverage.values[0],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].bar(third_bar, incid_cat3_subcat3["incidence_reduction"], width, color=color3,
          yerr=incid_cat3_subcat3["incidence_reduction_std"], label = incid_cat3_subcat3.Coverage.values[0],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].legend(title="$\\bf{Larvicide\ coverage}$", title_fontsize=6, fontsize=6,
             bbox_to_anchor=(1.75, .65), loc='upper right', ncol=1)
ax[2].axes.yaxis.set_ticklabels([])
ax[2].tick_params(axis='y', which='both', length=0)
ax[2].set_title("Larvicide Decay of "+ incid_cat3.Decay.values[0], fontweight="bold", fontsize=6)

# Targeting An. arabiensis
# Add some text for labels, title and custom x-axis tick labels, etc.
for subplot in ax:
    subplot.set_ylim(-13, 11)
    subplot.set_xticks(first_bar + width, incid_cat1_subcat1['Start_Day'], rotation=45, fontsize=6)
plt.savefig('1 (100 seeds). Incidence reduction plot targeting An. arabiensis.png', dpi=300, bbox_inches="tight")


# # Targeting An. funestus
# # Add some text for labels, title and custom x-axis tick labels, etc.
# for subplot in ax:
#     subplot.set_ylim(0, 100)
#     subplot.set_xticks(first_bar + width, incid_cat1_subcat1['Start_Day'], rotation=45, fontsize=6)
# plt.savefig('2. Incidence reduction plot targeting An. funestus.png', dpi=300, bbox_inches="tight")


# # Targeting both An. funestus and An. arabiensis
# # Add some text for labels, title and custom x-axis tick labels, etc.
# for subplot in ax:
#     subplot.set_ylim(0, 100)
#     subplot.set_xticks(first_bar + width, incid_cat1_subcat1['Start_Day'], rotation=45, fontweight="bold", fontsize=6)
# plt.savefig('3. Incidence reduction plot targeting both An. funestus and An. arabiensis.png', dpi=300, bbox_inches="tight")

plt.show()