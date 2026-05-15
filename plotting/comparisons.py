
import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

eir_inc_target_arab = pd.read_csv(
    "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_incidence_target_arab.csv")  # importing dataset for targeting arabiensis
eir_inc_target_arab["targeted_species"] = 'arab' #add variable to identify species targeted

eir_inc_target_fun = pd.read_csv(
     "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_incidence_target_arab.csv")  # importing dataset for targeting funestus
eir_inc_target_fun["targeted_species"] = 'fune' #add variable to identify species targeted

eir_inc_target_both = pd.read_csv(
     "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_incidence_target_arab.csv")  # importing dataset for targeting both species
eir_inc_target_both["targeted_species"] = 'both' #add variable to identify species targeted

eir_inc_spec_specif = pd.concat([eir_inc_target_arab, eir_inc_target_fun, eir_inc_target_both], ignore_index=True)


eir_inc_spec_specif.sort_values(by=['Decay', 'Coverage', 'Start_Day'], inplace=True) # sort the data so everything is produced in order

eir_inc_spec_specif['Start_Day'] = eir_inc_spec_specif['Start_Day'].replace([0, 100, 150, 200],
                                                                          ['Baseline', 'Day 100', 'Day 150', 'Day 200'])

eir_inc_spec_specif['Coverage'] = eir_inc_spec_specif['Coverage'].replace([0, 0.5, 0.7, 0.9],
                                                                          ['Baseline', '50', '70', '90'])

eir_inc_spec_specif['Decay'] = eir_inc_spec_specif['Decay'].replace([0, 7, 14, 21],
                                                                          ['Baseline', '7 days', '14 days', '21 days'])


eir_inc_spec_specif["cover_target_species"] = np.where(eir_inc_spec_specif["Coverage"]=='Baseline', "Baseline",
                                                       "kil_"+ eir_inc_spec_specif["targeted_species"] + '_'
                                                          + eir_inc_spec_specif["Coverage"])

eir_dec7 = eir_inc_spec_specif[(eir_inc_spec_specif['Decay'] == '7 days') | (eir_inc_spec_specif['Decay'] == 'Baseline')]   # for the larvicide Decay of 7 days
for cover_target_species, eir_dec7 in eir_dec7.groupby('cover_target_species'):
   globals()['eir_dec7_' + cover_target_species] = eir_dec7

eir_dec14 = eir_inc_spec_specif[(eir_inc_spec_specif['Decay'] == '14 days') | (eir_inc_spec_specif['Decay'] == 'Baseline')]   # for the larvicide Decay of 7 days
for cover_target_species, eir_dec14 in eir_dec14.groupby('cover_target_species'):
   globals()['eir_dec14_' + cover_target_species] = eir_dec14

eir_dec21 = eir_inc_spec_specif[(eir_inc_spec_specif['Decay'] == '14 days') | (eir_inc_spec_specif['Decay'] == 'Baseline')]   # for the larvicide Decay of 7 days
for cover_target_species, eir_dec21 in eir_dec21.groupby('cover_target_species'):
   globals()['eir_dec21_' + cover_target_species] = eir_dec21
   
   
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
ax[0].bar(first_bar, eir_dec7_Baseline["Annual EIR"], width,
          yerr=eir_dec7_Baseline["Annual EIR_std"])
ax[0].bar(second_bar, eir_dec7_kil_arab_50["Annual EIR"], width,
          yerr=eir_dec7_kil_arab_50["Annual EIR_std"])
ax[0].bar(third_bar, eir_dec7_kil_arab_70["Annual EIR"], width,
          yerr=eir_dec7_kil_arab_70["Annual EIR_std"])
ax[0].bar(fourth_bar, eir_dec7_kil_arab_90["Annual EIR"], width,
          yerr=eir_dec7_kil_arab_90["Annual EIR_std"])
ax[0].bar(fifth_bar, eir_dec7_kil_fune_50["Annual EIR"], width,
          yerr=eir_dec7_kil_fune_50["Annual EIR_std"])
ax[0].bar(sixth_bar, eir_dec7_kil_fune_70["Annual EIR"], width,
          yerr=eir_dec7_kil_fune_70["Annual EIR_std"])
ax[0].bar(seventh_bar, eir_dec7_kil_fune_90["Annual EIR"], width,
          yerr=eir_dec7_kil_fune_90["Annual EIR_std"])
ax[0].bar(eighth_bar, eir_dec7_kil_both_50["Annual EIR"], width,
          yerr=eir_dec7_kil_both_50["Annual EIR_std"])
ax[0].bar(nineth_bar, eir_dec7_kil_both_70["Annual EIR"], width,
          yerr=eir_dec7_kil_both_70["Annual EIR_std"])
ax[0].bar(tenth_bar, eir_dec7_kil_both_90["Annual EIR"], width,
          yerr=eir_dec7_kil_both_90["Annual EIR_std"])
ax[0].set_title("Larvicide decay of "+ eir_dec7_kil_arab_50.Decay.values[1], fontweight="bold", fontsize=6)
ax[0].set_ylabel("Annual EIR",  fontweight="bold", fontsize=7)
ax[0].tick_params(axis='both', which='major', labelsize=6)
ax[1].axes.xaxis.set_ticklabels([])
ax[0].set_title("Larvicide Decay of " + eir_dec7_kil_arab_50.Decay.values[1], fontweight="bold", fontsize=6)

ax[1].bar(first_bar, eir_dec14_Baseline["Annual EIR"], width,
          yerr=eir_dec14_Baseline["Annual EIR_std"])
ax[1].bar(second_bar, eir_dec14_kil_arab_50["Annual EIR"], width,
          yerr=eir_dec14_kil_arab_50["Annual EIR_std"])
ax[1].bar(third_bar, eir_dec14_kil_arab_70["Annual EIR"], width,
          yerr=eir_dec14_kil_arab_70["Annual EIR_std"])
ax[1].bar(fourth_bar, eir_dec14_kil_arab_90["Annual EIR"], width,
          yerr=eir_dec14_kil_arab_90["Annual EIR_std"])
ax[1].bar(fifth_bar, eir_dec14_kil_fune_50["Annual EIR"], width,
          yerr=eir_dec14_kil_fune_50["Annual EIR_std"])
ax[1].bar(sixth_bar, eir_dec14_kil_fune_70["Annual EIR"], width,
          yerr=eir_dec14_kil_fune_70["Annual EIR_std"])
ax[1].bar(seventh_bar, eir_dec14_kil_fune_90["Annual EIR"], width,
          yerr=eir_dec14_kil_fune_90["Annual EIR_std"])
ax[1].bar(eighth_bar, eir_dec14_kil_both_50["Annual EIR"], width,
          yerr=eir_dec14_kil_both_50["Annual EIR_std"])
ax[1].bar(nineth_bar, eir_dec14_kil_both_70["Annual EIR"], width,
          yerr=eir_dec14_kil_both_70["Annual EIR_std"])
ax[1].bar(tenth_bar, eir_dec14_kil_both_90["Annual EIR"], width,
          yerr=eir_dec14_kil_both_90["Annual EIR_std"])
ax[1].axes.xaxis.set_ticklabels([])
ax[1].set_title("Larvicide Decay of "+ eir_dec14_kil_arab_50.Decay.values[1], fontweight="bold", fontsize=6)


ax[2].bar(first_bar, eir_dec21_Baseline["Annual EIR"], width,
          yerr=eir_dec21_Baseline["Annual EIR_std"])
ax[2].bar(second_bar, eir_dec21_kil_arab_50["Annual EIR"], width,
          yerr=eir_dec21_kil_arab_50["Annual EIR_std"])
ax[2].bar(third_bar, eir_dec21_kil_arab_70["Annual EIR"], width,
          yerr=eir_dec21_kil_arab_70["Annual EIR_std"])
ax[2].bar(fourth_bar, eir_dec21_kil_arab_90["Annual EIR"], width,
          yerr=eir_dec21_kil_arab_90["Annual EIR_std"])
ax[2].bar(fifth_bar, eir_dec21_kil_fune_50["Annual EIR"], width,
          yerr=eir_dec21_kil_fune_50["Annual EIR_std"])
ax[2].bar(sixth_bar, eir_dec21_kil_fune_70["Annual EIR"], width,
          yerr=eir_dec21_kil_fune_70["Annual EIR_std"])
ax[2].bar(seventh_bar, eir_dec21_kil_fune_90["Annual EIR"], width,
          yerr=eir_dec21_kil_fune_90["Annual EIR_std"])
ax[2].bar(eighth_bar, eir_dec21_kil_both_50["Annual EIR"], width,
          yerr=eir_dec21_kil_both_50["Annual EIR_std"])
ax[2].bar(nineth_bar, eir_dec21_kil_both_70["Annual EIR"], width,
          yerr=eir_dec21_kil_both_70["Annual EIR_std"])
ax[2].bar(tenth_bar, eir_dec21_kil_both_90["Annual EIR"], width,
          yerr=eir_dec21_kil_both_90["Annual EIR_std"])
ax[2].legend(title="$\\bf{Larvicide\ coverage}$", title_fontsize=6, fontsize=6, loc='center right')
ax[2].set_title("Larvicide Decay of "+ eir_dec21_kil_arab_50.Decay.values[1], fontweight="bold", fontsize=6)
ax[2].set_xticks(first_bar + width, eir_dec21_kil_arab_50['Start_Day'], rotation=45, fontsize=6)

# Add some text for labels, title and custom x-axis tick labels, etc.
for subplot in ax:
    subplot.set_ylim(0, 45)


plt.show()

plt.savefig('4. Annual EIR plot targeting arabiensis.png', dpi=300, bbox_inches="tight")
# plt.savefig('5. Annual EIR plot targeting funestus.png', dpi=300, bbox_inches="tight")
# plt.savefig('6. Annual EIR plot targeting both species.png', dpi=300, bbox_inches="tight")




eir_dec7 = eir_inc_spec_specif[(eir_inc_spec_specif['Decay'] == '7 days') | (eir_inc_spec_specif['Decay'] == 'Baseline')]   # for the larvicide Decay of 7 days
eir_dec7_base = eir_dec7[eir_dec7['cover_target_species'] == 'Baseline']
eir_dec7_arab_cov50 = eir_dec7[eir_dec7['Coverage'] == '50%' & (eir_dec7['targeted_species'] == 'arab')]
eir_dec7_arab_cov70 = eir_dec7[(eir_dec7['Coverage'] == '70%') & (eir_dec7['targeted_species'] == 'arab')]
eir_dec7_arab_cov90 = eir_dec7[(eir_dec7['Coverage'] == '90%') & (eir_dec7['targeted_species'] == 'arab')]
eir_dec7_fune_cov50 = eir_dec7[(eir_dec7['Coverage'] == '50%') & (eir_dec7['targeted_species'] == 'fune')]
eir_dec7_fune_cov70 = eir_dec7[(eir_dec7['Coverage'] == '70%') & (eir_dec7['targeted_species'] == 'fune')]
eir_dec7_fune_cov90 = eir_dec7[(eir_dec7['Coverage'] == '90%') & (eir_dec7['targeted_species'] == 'fune')]
eir_dec7_both_cov50 = eir_dec7[(eir_dec7['Coverage'] == '50%') & (eir_dec7['targeted_species'] == 'both')]
eir_dec7_both_cov70 = eir_dec7[(eir_dec7['Coverage'] == '70%') & (eir_dec7['targeted_species'] == 'both')]
eir_dec7_both_cov90 = eir_dec7[(eir_dec7['Coverage'] == '90%') & (eir_dec7['targeted_species'] == 'both')]

# for the larvicide Decay of 14 days
eir_categ2 = eir_inc_spec_specif[(eir_inc_spec_specif['Decay'] == '14 days') | (eir_inc_spec_specif['Decay'] == 'Baseline')]
eir_categ2_subcat0 = eir_categ2[eir_categ2['cover_target_species'] == 'Baseline']
eir_categ2_subcat1 = eir_categ2[eir_categ2['cover_target_species'] == 'Targeting An. arabiensis at 50% LSM cover_target_species']
eir_categ2_subcat2 = eir_categ2[eir_categ2['cover_target_species'] == 'Targeting An. arabiensis at 70% LSM cover_target_species']
eir_categ2_subcat3 = eir_categ2[eir_categ2['cover_target_species'] == 'Targeting An. arabiensis at 90% LSM cover_target_species']
eir_categ2_subcat4 = eir_categ2[eir_categ2['cover_target_species'] == 'Targeting An. funestus at 50% LSM cover_target_species']
eir_categ2_subcat5 = eir_categ2[eir_categ2['cover_target_species'] == 'Targeting An. funestus at 70% LSM cover_target_species']
eir_categ2_subcat6 = eir_categ2[eir_categ2['cover_target_species'] == 'Targeting An. funestus at 90% LSM cover_target_species']
eir_categ2_subcat7 = eir_categ2[eir_categ2['cover_target_species'] == 'Targeting both species at 50% LSM cover_target_species']
eir_categ2_subcat8 = eir_categ2[eir_categ2['cover_target_species'] == 'Targeting both species at 70% LSM cover_target_species']
eir_categ2_subcat9 = eir_categ2[eir_categ2['cover_target_species'] == 'Targeting both species at 90% LSM cover_target_species']

# for the larvicide Decay of 21 days
eir_categ3 = eir_inc_spec_specif[(eir_inc_spec_specif['Decay'] == '21 days') | (eir_inc_spec_specif['Decay'] == 'Baseline')]  # for the larvicide Decay of 70%
eir_categ3_subcat0 = eir_categ3[eir_categ3['cover_target_species'] == 'Baseline']
eir_categ3_subcat1 = eir_categ3[eir_categ3['cover_target_species'] == 'Targeting An. arabiensis at 50% LSM cover_target_species']
eir_categ3_subcat2 = eir_categ3[eir_categ3['cover_target_species'] == 'Targeting An. arabiensis at 70% LSM cover_target_species']
eir_categ3_subcat3 = eir_categ3[eir_categ3['cover_target_species'] == 'Targeting An. arabiensis at 90% LSM cover_target_species']
eir_categ3_subcat4 = eir_categ3[eir_categ3['cover_target_species'] == 'Targeting An. funestus at 50% LSM cover_target_species']
eir_categ3_subcat5 = eir_categ3[eir_categ3['cover_target_species'] == 'Targeting An. funestus at 70% LSM cover_target_species']
eir_categ3_subcat6 = eir_categ3[eir_categ3['cover_target_species'] == 'Targeting An. funestus at 90% LSM cover_target_species']
eir_categ3_subcat7 = eir_categ3[eir_categ3['cover_target_species'] == 'Targeting both species at 50% LSM cover_target_species']
eir_categ3_subcat8 = eir_categ3[eir_categ3['cover_target_species'] == 'Targeting both species at 70% LSM cover_target_species']
eir_categ3_subcat9 = eir_categ3[eir_categ3['cover_target_species'] == 'Targeting both species at 90% LSM cover_target_species']



