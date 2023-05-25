
import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Data for Intervention targeting An. arabiensis alone
eir_incidence_data = pd.read_csv(
    "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_incidence_target_arab.csv")  # importing dataset for targeting arabiensis

# # Data for Intervention targeting An. funestus alone
# eir_incidence_data = pd.read_csv(
#     "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_incidence_target_fune.csv")  # importing dataset for targeting funestus

# # Data for Intervention targeting both An. funestus and An. arabiensis
# eir_incidence_data = pd.read_csv(
#     "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_incidence_target_both.csv")  # importing dataset for targeting both species

eir_incidence_data.sort_values(by=['Decay', 'Coverage', 'Start_Day'], inplace=True) # sort the data so everything is produced in order

eir_incidence_data['Start_Day'] = eir_incidence_data['Start_Day'].replace([0, 100, 150, 200],
                                                                          ['Baseline', 'Day 100', 'Day 150', 'Day 200'])

eir_incidence_data['Coverage'] = eir_incidence_data['Coverage'].replace([0, 0.5, 0.7, 0.9],
                                                                          ['Baseline', '50', '70', '90'])

eir_incidence_data['Decay'] = eir_incidence_data['Decay'].replace([0, 7, 14, 21],
                                                                          ['Baseline', '7 days', '14 days', '21 days'])


eir_larv_dec7 = eir_incidence_data[(eir_incidence_data['Decay'] == '7 days') | (eir_incidence_data['Decay'] == 'Baseline')]   # for the larvicide Decay of 7 days
for Coverage, eir_larv_dec7 in eir_larv_dec7.groupby('Coverage'):
   globals()['eir_larv_dec7_' + Coverage] = eir_larv_dec7

eir_larv_dec14 = eir_incidence_data[(eir_incidence_data['Decay'] == '14 days') | (eir_incidence_data['Decay'] == 'Baseline')]   # for the larvicide Decay of 14 days
for Coverage, eir_larv_dec14 in eir_larv_dec14.groupby('Coverage'):
   globals()['eir_larv_dec14_' + Coverage] = eir_larv_dec14

eir_larv_dec21 = eir_incidence_data[(eir_incidence_data['Decay'] == '21 days') | (eir_incidence_data['Decay'] == 'Baseline')]  # for the larvicide Decay of 70%
for Coverage, eir_larv_dec21 in eir_larv_dec21.groupby('Coverage'):
   globals()['eir_larv_dec21_' + Coverage] = eir_larv_dec21


#Colours of the bars
color1 = ["#ccd5da"]
color2 = ["#99abb5"]
color3 = ["#668290"]
color4 = ["#32586b"]

## Location of bars in the plot
width = 0.2  # the width of the bars

first_bar = np.arange(len(eir_larv_dec7_50['Coverage']))
second_bar = [i + width for i in first_bar]
third_bar = [i + width for i in second_bar]
fourth_bar = [i + width for i in third_bar]

fig, ax = plt.subplots(1, 3)

#####Ploting incidence rate
ax[0].bar(first_bar, eir_larv_dec7_Baseline["Annual EIR"], width, color=color1,
          yerr=eir_larv_dec7_Baseline["Annual EIR_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].bar(second_bar, eir_larv_dec7_50["Annual EIR"], width, color=color2,
          yerr=eir_larv_dec7_50["Annual EIR_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].bar(third_bar, eir_larv_dec7_70["Annual EIR"], width, color=color3,
          yerr=eir_larv_dec7_70["Annual EIR_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].bar(fourth_bar, eir_larv_dec7_90["Annual EIR"], width, color=color4,
          yerr=eir_larv_dec7_90["Annual EIR_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].set_ylabel("Annual EIR",  fontweight="bold", fontsize=7)
ax[0].tick_params(axis='both', which='major', labelsize=6)
ax[0].set_title("Larvicide Decay of "+ eir_larv_dec7_50.Decay.values[1], fontweight="bold", fontsize=6)

ax[1].bar(first_bar, eir_larv_dec14_Baseline["Annual EIR"], width, color=color1,
          yerr=eir_larv_dec14_Baseline["Annual EIR_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].bar(second_bar, eir_larv_dec14_50["Annual EIR"], width, color=color2,
          yerr=eir_larv_dec14_50["Annual EIR_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].bar(third_bar, eir_larv_dec14_70["Annual EIR"], width, color=color3,
          yerr=eir_larv_dec14_70["Annual EIR_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].bar(fourth_bar, eir_larv_dec14_90["Annual EIR"], width, color=color4,
          yerr=eir_larv_dec14_90["Annual EIR_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].axes.yaxis.set_ticklabels([])
ax[1].tick_params(axis='y', which='both', length=0)
ax[1].set_title("Larvicide Decay of "+ eir_larv_dec14_50.Decay.values[1], fontweight="bold", fontsize=6)


ax[2].bar(first_bar, eir_larv_dec21_Baseline["Annual EIR"], width, color=color1,
          yerr=eir_larv_dec21_Baseline["Annual EIR_std"], label = eir_larv_dec21_Baseline.Coverage.values[0],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].bar(second_bar, eir_larv_dec21_50["Annual EIR"], width, color=color2,
          yerr=eir_larv_dec21_50["Annual EIR_std"], label = eir_larv_dec21_50.Coverage.values[1],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].bar(third_bar, eir_larv_dec21_70["Annual EIR"], width, color=color3,
          yerr=eir_larv_dec21_70["Annual EIR_std"], label = eir_larv_dec21_70.Coverage.values[1],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].bar(fourth_bar, eir_larv_dec21_90["Annual EIR"], width, color=color4,
          yerr=eir_larv_dec21_90["Annual EIR_std"], label = eir_larv_dec21_90.Coverage.values[1],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].legend(title="$\\bf{Larvicide\ coverage}$", title_fontsize=6, fontsize=6,
             bbox_to_anchor=(1.75, .65), loc='upper right', ncol=1)
ax[2].axes.yaxis.set_ticklabels([])
ax[2].tick_params(axis='y', which='both', length=0)
ax[2].set_title("Larvicide Decay of "+ eir_larv_dec21_50.Decay.values[1], fontweight="bold", fontsize=6)

# # Targeting An. arabiensis
# # Add some text for labels, title and custom x-axis tick labels, etc.
# for subplot in ax:
#     subplot.set_ylim(0, 45)
#     subplot.set_xticks(first_bar + width, eir_larv_dec7_50['Start_Day'], rotation=45, fontsize=6)
# plt.savefig('4a. Annual EIR plot targeting arabiensis.png', dpi=300, bbox_inches="tight")


# # Targeting An. funestus
# # Add some text for labels, title and custom x-axis tick labels, etc.
# for subplot in ax:
#     subplot.set_ylim(0, 35)
#     subplot.set_xticks(first_bar + width, eir_larv_dec7_50['Start_Day'], rotation=45, fontsize=6)
# plt.savefig('5a. Annual EIR plot targeting funestus.png', dpi=300, bbox_inches="tight")


# Targeting both An. funestus and An. arabiensis
# # Add some text for labels, title and custom x-axis tick labels, etc.
# for subplot in ax:
#     subplot.set_ylim(0, 35)
#     subplot.set_xticks(first_bar + width, eir_larv_dec7_50['Start_Day'], rotation=45, fontsize=6)
# plt.savefig('6a. Annual EIR plot targeting both species.png', dpi=300, bbox_inches="tight")

plt.show()