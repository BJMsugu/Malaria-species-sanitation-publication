from pickle import TRUE

import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
import numpy as np

# Data for Intervention targeting An. arabiensis alone
full_arab = pd.read_csv(
    "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_incidence_target_arab_full.csv")  # importing dataset
full_arab["targ_spec"] = 'arab'  # add variable to identify species targeted

# Intervention targeting An. funestus alone
full_fune = pd.read_csv(
    "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_incidence_target_fune_full.csv")  # importing dataset for targeting funestus
full_fune["targ_spec"] = 'fune'  # add variable to identify species targeted

# Intervention targeting both An. funestus and An. arabiensis
full_both = pd.read_csv(
    "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_incidence_target_both_full.csv")  # importing dataset for targeting both species
full_both["targ_spec"] = 'both'  # add variable to identify species targeted


eir_inc = pd.concat([full_arab, full_fune, full_both], ignore_index=True)

eir_inc_base = full_fune[full_fune['Coverage'] == 0] #Sect baseline dataset

eir_inc_base = eir_inc_base.rename(columns={"New Clinical Cases": "New Clinical Cases_baseline"})
eir_inc_base = eir_inc_base.rename(columns={"Annual EIR": "Annual EIR_baseline"})
eir_inc_interv_full = eir_inc[eir_inc['Coverage'] > 0]

eir_inc_interv_full = pd.merge(eir_inc_interv_full, eir_inc_base[['New Clinical Cases_baseline', 'Annual EIR_baseline',
                                                          'Run_Number']], on='Run_Number', how='left')

eir_inc_interv_full['incidence_reduction'] = ((eir_inc_interv_full['New Clinical Cases_baseline'] -
                                          eir_inc_interv_full['New Clinical Cases']) /
                                         eir_inc_interv_full['New Clinical Cases_baseline']) * 100
eir_inc_interv_full['eir_reduction'] = ((eir_inc_interv_full['Annual EIR_baseline'] - eir_inc_interv_full['Annual EIR'])
                                   / eir_inc_interv_full['Annual EIR_baseline']) * 100

eir_inc_interv = eir_inc_interv_full.groupby(["Coverage", "Decay", "Start_Day", "targ_spec"])[
    'incidence_reduction', 'eir_reduction'].apply(np.mean).reset_index()

eir_inc_interv['incidence_reduction_std'] = list(
    eir_inc_interv_full.groupby(["Coverage", "Decay", "Start_Day", "targ_spec"])['incidence_reduction'].apply(np.std))
eir_inc_interv['eir_reduction_std'] = list(
    eir_inc_interv_full.groupby(["Coverage", "Decay", "Start_Day", "targ_spec"])['eir_reduction'].apply(np.std))



eir_inc_interv.sort_values(by=['Decay', 'Coverage', 'Start_Day'], inplace=True) # sort the data so everything is produced in a sorted order

eir_inc_interv['Start_Day'] = eir_inc_interv['Start_Day'].replace([0, 100, 150, 200],
                                                                          ['Baseline', 'Day 100', 'Day 150', 'Day 200'])

eir_inc_interv['Coverage'] = eir_inc_interv['Coverage'].replace([0, 0.5, 0.7, 0.9],
                                                                          ['Baseline', '50', '70', '90'])

eir_inc_interv['Decay'] = eir_inc_interv['Decay'].replace([0, 7, 14, 21],
                                                                          ['Baseline', '7 days', '14 days', '21 days'])


eir_inc_interv["cover_target_species"] = np.where(eir_inc_interv["Coverage"] == 'Baseline', "Baseline",
                                                       "kil_" + eir_inc_interv["targ_spec"] + '_'
                                                       + eir_inc_interv["Coverage"])

eir_dec7 = eir_inc_interv[(eir_inc_interv['Decay'] == '7 days') | (
            eir_inc_interv['Decay'] == 'Baseline')]  # for the larvicide Decay of 7 days
for cover_target_species, eir_dec7 in eir_dec7.groupby('cover_target_species'):
    globals()['eir_dec7_' + cover_target_species] = eir_dec7

eir_dec14 = eir_inc_interv[(eir_inc_interv['Decay'] == '14 days') | (
            eir_inc_interv['Decay'] == 'Baseline')]  # for the larvicide Decay of 7 days
for cover_target_species, eir_dec14 in eir_dec14.groupby('cover_target_species'):
    globals()['eir_dec14_' + cover_target_species] = eir_dec14

eir_dec21 = eir_inc_interv[(eir_inc_interv['Decay'] == '21 days') | (
            eir_inc_interv['Decay'] == 'Baseline')]  # for the larvicide Decay of 7 days
for cover_target_species, eir_dec21 in eir_dec21.groupby('cover_target_species'):
    globals()['eir_dec21_' + cover_target_species] = eir_dec21


#Bar colours
color1 = ["#f9d4af"]
color2 = ["#c17171"]
color3 = ["#763131"]
color4 = ["#ccd5da"]
color5 = ["#99abb5"]
color6 = ["#668290"]
color7 = ["#e6f0e7"]
color8 = ["#c0d4c3"]
color9 = ["#abc5ae"]

## Location of bars in the plot
width = 0.08  # the width of the bars

first_bar = np.arange(len(eir_dec7_kil_arab_50['Coverage']))
second_bar = [i + width for i in first_bar]
third_bar = [i + width for i in second_bar]
fourth_bar = [i + width for i in third_bar]
fifth_bar = [i + width for i in fourth_bar]
sixth_bar = [i + width for i in fifth_bar]
seventh_bar = [i + width for i in sixth_bar]
eighth_bar = [i + width for i in seventh_bar]
nineth_bar = [i + width for i in eighth_bar]
tenth_bar = [i + width for i in nineth_bar]

fig, ax = plt.subplots(3, 1)

#####Ploting incidence rate
ax[0].bar(first_bar, eir_dec7_kil_arab_50["incidence_reduction"], width, color=color1,
          yerr=eir_dec7_kil_arab_50["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].bar(second_bar, eir_dec7_kil_arab_70["incidence_reduction"], width, color=color2,
          yerr=eir_dec7_kil_arab_70["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].bar(third_bar, eir_dec7_kil_arab_90["incidence_reduction"], width, color=color3,
          yerr=eir_dec7_kil_arab_90["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].bar(fourth_bar, eir_dec7_kil_fune_50["incidence_reduction"], width, color=color4,
          yerr=eir_dec7_kil_fune_50["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].bar(fifth_bar, eir_dec7_kil_fune_70["incidence_reduction"], width, color=color5,
          yerr=eir_dec7_kil_fune_70["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].bar(sixth_bar, eir_dec7_kil_fune_90["incidence_reduction"], width, color=color6,
          yerr=eir_dec7_kil_fune_90["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].bar(seventh_bar, eir_dec7_kil_both_50["incidence_reduction"], width, color=color7,
          yerr=eir_dec7_kil_both_50["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].bar(eighth_bar, eir_dec7_kil_both_70["incidence_reduction"], width, color=color8,
          yerr=eir_dec7_kil_both_70["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].bar(nineth_bar, eir_dec7_kil_both_90["incidence_reduction"], width, color=color9,
          yerr=eir_dec7_kil_both_90["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[0].set_title("Larvicide decay of "+ eir_dec7_kil_arab_50.Decay.values[1], fontweight="bold", fontsize=6)
ax[0].tick_params(axis='y', which='major', labelsize=6)
ax[0].tick_params(axis='x', which='both', length=0)
ax[0].axes.xaxis.set_ticklabels([])
ax[0].set_xticks(first_bar + (4.5*width))
ax[0].set_title("Larvicide Decay of " + eir_dec7_kil_arab_50.Decay.values[0], fontweight="bold", fontsize=6)


ax[1].bar(first_bar, eir_dec14_kil_arab_50["incidence_reduction"], width, color=color1,
          yerr=eir_dec14_kil_arab_50["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].bar(second_bar, eir_dec14_kil_arab_70["incidence_reduction"], width, color=color2,
          yerr=eir_dec14_kil_arab_70["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].bar(third_bar, eir_dec14_kil_arab_90["incidence_reduction"], width, color=color3,
          yerr=eir_dec14_kil_arab_90["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].bar(fourth_bar, eir_dec14_kil_fune_50["incidence_reduction"], width, color=color4,
          yerr=eir_dec14_kil_fune_50["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].bar(fifth_bar, eir_dec14_kil_fune_70["incidence_reduction"], width, color=color5,
          yerr=eir_dec14_kil_fune_70["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].bar(sixth_bar, eir_dec14_kil_fune_90["incidence_reduction"], width, color=color6,
          yerr=eir_dec14_kil_fune_90["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].bar(seventh_bar, eir_dec14_kil_both_50["incidence_reduction"], width, color=color7,
          yerr=eir_dec14_kil_both_50["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].bar(eighth_bar, eir_dec14_kil_both_70["incidence_reduction"], width, color=color8,
          yerr=eir_dec14_kil_both_70["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].bar(nineth_bar, eir_dec14_kil_both_90["incidence_reduction"], width, color=color9,
          yerr=eir_dec14_kil_both_90["incidence_reduction_std"], error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[1].tick_params(axis='y', which='major', labelsize=6)
ax[1].tick_params(axis='x', which='both', length=0)
ax[1].axes.xaxis.set_ticklabels([])
ax[1].set_xticks(first_bar + (4.5*width))
ax[1].set_title("Larvicide Decay of "+ eir_dec14_kil_arab_50.Decay.values[0], fontweight="bold", fontsize=6)


ax[2].bar(first_bar, eir_dec21_kil_arab_50["incidence_reduction"], width, color=color1,
          yerr=eir_dec21_kil_arab_50["incidence_reduction_std"], label = eir_dec21_kil_arab_50.Coverage.values[0],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].bar(second_bar, eir_dec21_kil_arab_70["incidence_reduction"], width, color=color2,
          yerr=eir_dec21_kil_arab_70["incidence_reduction_std"], label = eir_dec21_kil_arab_70.Coverage.values[0],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].bar(third_bar, eir_dec21_kil_arab_90["incidence_reduction"], width, color=color3,
          yerr=eir_dec21_kil_arab_90["incidence_reduction_std"], label = eir_dec21_kil_arab_90.Coverage.values[0],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].bar(fourth_bar, eir_dec21_kil_fune_50["incidence_reduction"], width, color=color4,
          yerr=eir_dec21_kil_fune_50["incidence_reduction_std"], label = eir_dec21_kil_fune_50.Coverage.values[0],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].bar(fifth_bar, eir_dec21_kil_fune_70["incidence_reduction"], width, color=color5,
          yerr=eir_dec21_kil_fune_70["incidence_reduction_std"], label = eir_dec21_kil_fune_70.Coverage.values[0],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].bar(sixth_bar, eir_dec21_kil_fune_90["incidence_reduction"], width, color=color6,
          yerr=eir_dec21_kil_fune_90["incidence_reduction_std"], label = eir_dec21_kil_fune_90.Coverage.values[0],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].bar(seventh_bar, eir_dec21_kil_both_50["incidence_reduction"], width, color=color7,
          yerr=eir_dec21_kil_both_50["incidence_reduction_std"], label = eir_dec21_kil_both_50.Coverage.values[0],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].bar(eighth_bar, eir_dec21_kil_both_70["incidence_reduction"], width, color=color8,
          yerr=eir_dec21_kil_both_70["incidence_reduction_std"], label = eir_dec21_kil_both_70.Coverage.values[0],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].bar(nineth_bar, eir_dec21_kil_both_90["incidence_reduction"], width, color=color9,
          yerr=eir_dec21_kil_both_90["incidence_reduction_std"], label = eir_dec21_kil_both_90.Coverage.values[0],
          error_kw=dict(lw=.5, capsize=.5, capthick=.5))
ax[2].tick_params(axis='y', which='major', labelsize=6)
ax[2].legend(title="$\\bf{Larvicide\ coverage}$", title_fontsize=6, fontsize=6,
             bbox_to_anchor=(1.25, 2), loc='upper right', ncol=1)
ax[2].set_title("Larvicide Decay of "+ eir_dec21_kil_arab_50.Decay.values[0], fontweight="bold", fontsize=6)
ax[2].set_xticks(first_bar + (4.5*width), eir_dec21_kil_arab_50['Start_Day'], rotation=45, fontsize=6)

# Add some text for labels, title and custom x-axis tick labels, etc.
fig.text(0.04, 0.5, 'Reduction in clinical cases', va='center', fontsize=7, fontweight="bold", rotation='vertical')
fig.subplots_adjust(hspace=0.35)
for subplot in ax:
    subplot.set_ylim(-15, 100)
    subplot.axhline(y=0, color='black', linestyle='-', lw=.1)

plt.savefig('7. Reduction of incidence reduction combined for different targets.png', dpi=300, bbox_inches="tight")

plt.show()