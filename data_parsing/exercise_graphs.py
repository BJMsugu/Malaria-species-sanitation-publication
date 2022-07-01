# EXERCISE Graphs - Plotting graphs
# Using data from Halfan's (2016) and Kaindoa's (2017) paper plot different graphs to represent the data.

import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt
import calendar
from datetime import datetime

# first import the given dataset
Halfan_data = pd.read_csv('Halfan_Dataset.csv')  # importing dataset
Kaindoa_data = pd.read_csv('Kaindoa_Dataset.csv')  # importing dataset


# Extracting and summarizing Halfan's dataset to get monthly biting rates for two vectors
Kaindoa_data_sum = Kaindoa_data.groupby(['Month', 'villagename']).mean()[['gambiaeunfed', 'funestusunfed']]  # Get monthly biting rates
Kaindoa_data_summary = Kaindoa_data_sum.reset_index()

Kaindoa_data_summary.rename(columns={'funestusunfed': 'Biting_rates_Fune', 'gambiaeunfed': 'Biting_rates_Gamb'},
                           inplace=True)  # Rename biting rates variables

# June_data = {'Month': 'Jun', 'Biting_rates_Fune': "", 'Biting_rates_Gamb': ""}
# Halfan_data_summary = Halfan_data_summary.append(June_data, ignore_index=True)

# Halfan_data_summary["Month"] = Halfan_data_summary["Month"].apply(
#     lambda x: x.split(".")[0])  # Rename names of the months

Kaindoa_data_summary["Month"] = Kaindoa_data_summary["Month"].apply(
    lambda x: x[: 3])  # Making sure all months are properly abbreviated to only three letters

Kaindoa_data_summary["Month"] = Kaindoa_data_summary["Month"] \
    .apply(lambda x: list(calendar.month_abbr).index(x))  # Converting months abbreviations to numbers

Kaindoa_data_summary = Kaindoa_data_summary.sort_values(by=['Month'])

Kaindoa_data_summary["Month"] = Kaindoa_data_summary["Month"] \
    .apply(lambda x: calendar.month_abbr[x])  # Converting months abbreviations to numbers


# Extracting and summarizing Halfan's dataset to get monthly biting rates for two vectors
Halfan_data_sum = Halfan_data.groupby(['Month', 'Village']).mean()[['An.funestus', 'An.gambiae']]  # Get monthly biting rates
Halfan_data_summary = Halfan_data_sum.reset_index()

Halfan_data_summary.rename(columns={'An.funestus': 'Biting_rates_Fune', 'An.gambiae': 'Biting_rates_Gamb'},
                           inplace=True)  # Rename biting rates variables

Halfan_data_summary["Month"] = Halfan_data_summary["Month"].apply(
    lambda x: x[: 3])  # Making sure all months are properly abbreviated to only three letters

Halfan_data_summary["Month"] = Halfan_data_summary["Month"] \
    .apply(lambda x: list(calendar.month_abbr).index(x))  # Converting months abbreviations to numbers

Halfan_data_summary = Halfan_data_summary.sort_values(by=['Month'])

rng = range(1,13)
Halfan_data_summary = (Halfan_data_summary.set_index('Month')
         .groupby('Village')
         .apply(lambda x: x.reindex(rng))
         .rename_axis(('Village','Month'))
         .drop('Village', axis=1)
         .reset_index()
        )
Halfan_data_summary["Biting_rates_Fune"] = (Halfan_data_summary["Biting_rates_Fune"]  # filling missing variables
                                            .ffill() + Halfan_data_summary["Biting_rates_Fune"].bfill()) / 2
Halfan_data_summary["Biting_rates_Gamb"] = (Halfan_data_summary["Biting_rates_Gamb"]  # filling missing variables
                                            .ffill() + Halfan_data_summary["Biting_rates_Gamb"].bfill()) / 2

Halfan_data_summary["Month"] = Halfan_data_summary["Month"] \
    .apply(lambda x: calendar.month_abbr[x])  # Converting months abbreviations to numbers

## Recalculating estimates for all the totals, aggregating the villages for plotting

Kaindoa_data_sum_2 = Kaindoa_data_summary.groupby(['Month']).mean()[['Biting_rates_Fune', 'Biting_rates_Gamb']]  # Get monthly biting rates
Kaindoa_data_summary_2 = Kaindoa_data_sum_2.reset_index()
Kaindoa_data_summary_2["Month"] = Kaindoa_data_summary_2["Month"] \
    .apply(lambda x: list(calendar.month_abbr).index(x))  # Converting months abbreviations to numbers
Kaindoa_data_summary_2 = Kaindoa_data_summary_2.sort_values(by=['Month'])
Kaindoa_data_summary_2["Month"] = Kaindoa_data_summary_2["Month"] \
    .apply(lambda x: calendar.month_abbr[x])  # Converting months abbreviations to numbers


Halfan_data_sum_2 = Halfan_data_summary.groupby(['Month']).mean()[['Biting_rates_Fune', 'Biting_rates_Gamb']]  # Get monthly biting rates
Halfan_data_summary_2 = Halfan_data_sum_2.reset_index()
Halfan_data_summary_2["Month"] = Halfan_data_summary_2["Month"] \
    .apply(lambda x: list(calendar.month_abbr).index(x))  # Converting months abbreviations to numbers
Halfan_data_summary_2 = Halfan_data_summary_2.sort_values(by=['Month'])
Halfan_data_summary_2["Month"] = Halfan_data_summary_2["Month"] \
    .apply(lambda x: calendar.month_abbr[x])  # Converting months abbreviations to numbers


# Plotting a time series graph of An. funestus from Halfan's data
Fun_halfan = Halfan_data_summary_2["Biting_rates_Fune"]
Month_halfan = Halfan_data_summary_2["Month"]
Halfan_Fune_Plot = plt.plot(Month_halfan, Fun_halfan)
Halfan_Fune_Plot = plt.ylabel("Number of mosquitoes per trap per night")
Halfan_Fune_Plot = plt.title("Biting rates of An. funestus from Halfan's data")
plt.savefig("Biting rates of An. funestus from Halfan's data.png", dpi=300)
plt.show()

# Plotting a time series graph of An. funestus from Kaindoa's data
Fun_kaindoa = Kaindoa_data_summary_2["Biting_rates_Fune"]
Month_kaindoa = Kaindoa_data_summary_2["Month"]
Kaindoa_Fune_Plot = plt.plot(Month_kaindoa, Fun_kaindoa)
Kaindoa_Fune_Plot = plt.ylabel("Number of mosquitoes per trap per night")
Kaindoa_Fune_Plot = plt.title("Biting rates of An. funestus from Kaindoa's data")
plt.savefig("Biting rates of An. funestus from Kaindoa's data.png", dpi=300)
plt.show()

# Plotting a time series graph of An. gambiae from Halfan's data
Gamb_halfan = Halfan_data_summary_2["Biting_rates_Gamb"]
Halfan_Gamb_Plot = plt.plot(Month_halfan, Gamb_halfan)
Halfan_Gamb_Plot = plt.ylabel("Number of mosquitoes per trap per night")
Halfan_Gamb_Plot = plt.title("Biting rates of An. gambiae from Halfan's data")
plt.savefig("Biting rates of An. gambiae from Halfan's data.png", dpi=300)
plt.show()

# Plotting a time series graph of An. gambiae from Kaindoa's data
Gamb_kaindoa = Kaindoa_data_summary_2["Biting_rates_Gamb"]
Kaindoa_Gamb_Plot = plt.plot(Month_kaindoa, Gamb_kaindoa)
Kaindoa_Gamb_Plot = plt.ylabel("Number of mosquitoes per trap per night")
Kaindoa_Gamb_Plot = plt.title("Biting rates of An. gambiae from Kaindoa's data")
plt.savefig("Biting rates of An. gambiae from Kaindoa's data.png", dpi=300)
plt.show()

# Plotting a time series graph of An. funestus and An. gambiae from Halfan's data in the same plot
Halfan_FunGamb_Plot = plt.stackplot(Month_halfan, Fun_halfan, Gamb_halfan, labels=["An. funestus", "An. gambiae"])
Halfan_FunGamb_Plot = plt.title("Biting rates of An. funestus and An. gambiae from Halfan's data")
Halfan_FunGamb_Plot = plt.ylabel("Number of mosquitoes per trap per night")
Halfan_FunGamb_Plot = plt.legend(loc='upper left')
plt.savefig("Biting rates of An. funestus and An. gambiae from Halfan's data.png", dpi=300)
plt.show()

# Plotting a time series graph of An. funestus and An. gambiae from Kaindoa's data in the same plot
Kaindoa_FunGamb_Plot = plt.stackplot(Month_kaindoa, Fun_kaindoa, Gamb_kaindoa, labels=["An. funestus", "An. gambiae"])
Kaindoa_FunGamb_Plot = plt.title("Biting rates of An. funestus and An. gambiae from Kaindoa's data")
Kaindoa_FunGamb_Plot = plt.ylabel("Number of mosquitoes per trap per night")
Kaindoa_FunGamb_Plot = plt.legend(loc='upper left')
plt.savefig("Biting rates of An. funestus and An. gambiae from Kaindoa's data.png", dpi=300)
plt.show()


#Plotting a time series graph of An. funestus from Kaindoa's and Halfan's data in the same plot
HalKai_Fune_Plot = plt.stackplot(Month_kaindoa, Fun_halfan, Fun_kaindoa, labels=["Halfan's data", "Kaindoa's data"])
HalKai_Fune_Plot = plt.title("Biting rates of An. funestus from both Halfan's and Kaindoa's data")
HalKai_Fune_Plot = plt.ylabel("Number of mosquitoes per trap per night")
HalKai_Fune_Plot = plt.legend(loc='upper left')
plt.savefig("Biting rates of An. funestus from both Halfan's and Kaindoa's data.png", dpi=300)
plt.show()

# Plotting a time series graph of An. gambiae from Kaindoa's and Halfan's data in the same plot
HalKai_Gamb_Plot = plt.stackplot(Month_kaindoa, Gamb_halfan, Gamb_kaindoa, labels=["Halfan's data", "Kaindoa's data"])
HalKai_Gamb_Plot = plt.title("Biting rates of An. gambiae from both Halfan's and Kaindoa's data")
HalKai_Gamb_Plot = plt.ylabel("Number of mosquitoes per trap per night")
HalKai_Gamb_Plot = plt.legend(loc='upper left')
plt.savefig("Biting rates of An. gambiae from both Halfan's and Kaindoa's data.png", dpi=300)
plt.show()



# Plotting a panel of time series graph of An. funestus from Kaindoa's and Halfan's data
panel_1, Panel_Fun_HalKai = plt.subplots(2)
panel_1.suptitle("A panel of An. funestus from Kaindoa's and Halfan's data")
Panel_Fun_HalKai[0].plot(Month_halfan, Fun_halfan)
Panel_Fun_HalKai[0].set_title("Halfan's data")
Panel_Fun_HalKai[1].plot(Month_kaindoa, Fun_kaindoa)
Panel_Fun_HalKai[1].set_title("Kaindoa's data")
for panel_fun in panel_1.get_axes():
    panel_fun.label_outer()
Panel_Fun_HalKai = plt.ylabel("Number of mosquitoes per trap per night")
plt.show()

# Plotting a panel of time series graph of An. gambiae from Kaindoa's and Halfan's data
panel_2, Panel_Gamb_HalKai = plt.subplots(2)
panel_2.suptitle("A panel of An. gambiae from Kaindoa's and Halfan's data")
Panel_Gamb_HalKai[0].plot(Month_halfan, Gamb_halfan)
Panel_Gamb_HalKai[0].set_title("Halfan's data")
Panel_Gamb_HalKai[1].plot(Month_kaindoa, Gamb_kaindoa)
Panel_Gamb_HalKai[1].set_title("Kaindoa's data")
for panel_gamb in panel_2.get_axes():
    panel_gamb.label_outer()
Panel_Gamb_HalKai = plt.ylabel("Number of mosquitoes per trap per night")
plt.show()

# Plotting a panel of time series graph of An. funestus and An. gambiae from Halfan's data
panel_3, Panel_FuneGamb_Halfan = plt.subplots(2)
panel_3.suptitle("A panel of An. funestus and An. gambiae from Halfan's data")
Panel_FuneGamb_Halfan[0].plot(Month_halfan, Fun_halfan)
Panel_FuneGamb_Halfan[0].set_title("An. funestus")
Panel_FuneGamb_Halfan[1].plot(Month_halfan, Gamb_halfan)
Panel_FuneGamb_Halfan[1].set_title("An. gambiae")
for panel_gamb in panel_3.get_axes():
    panel_gamb.label_outer()
Panel_FuneGamb_Halfan = plt.ylabel("Number of mosquitoes per trap per night")
plt.show()

# Plotting a panel of time series graph of An. funestus and An. gambiae from Kaindoa's data
panel_4, Panel_FuneGamb_kaindoa = plt.subplots(2)
panel_4.suptitle("A panel of An. funestus and An. gambiae from Kaindoa's data")
Panel_FuneGamb_kaindoa[0].plot(Month_kaindoa, Fun_halfan)
Panel_FuneGamb_kaindoa[0].set_title("An. funestus")
Panel_FuneGamb_kaindoa[1].plot(Month_kaindoa, Gamb_halfan)
Panel_FuneGamb_kaindoa[1].set_title("An. gambiae")
for panel_gamb in panel_4.get_axes():
    panel_gamb.label_outer()
Panel_FuneGamb_kaindoa = plt.ylabel("Number of mosquitoes per trap per night")
plt.show()



# Slicing the Kaindoa and Halfan's data for plotting graph for each village for plotting village data

Halfan_mav = Halfan_data_summary[Halfan_data_summary["Village"]=="Mavimba"] #Slicing a subset of data from Halfan's data
Halfan_min = Halfan_data_summary[Halfan_data_summary.Village=="Minepa"]
Halfan_kiv = Halfan_data_summary[Halfan_data_summary.Village=="Kivukoni"] #Slicing a subset of data from Halfan's data

Kaindoa_mav = Kaindoa_data_summary[Kaindoa_data_summary.villagename=="Mavimba"]
Kaindoa_min = Kaindoa_data_summary[Kaindoa_data_summary.villagename=="Minepa"]
Kaindoa_kiv = Kaindoa_data_summary[Kaindoa_data_summary.villagename=="Kivukoni"]

#Ploting the panels of An. funestus for both Halfan and Kaindoa data per village
panel_fun, Panel_fun_vil = plt.subplots(3,2)
panel_fun.suptitle("A panel of An. funestus from Kaindoa's and Halfan's data")
Panel_fun_vil[0,0].plot('Month', 'Biting_rates_Fune', data=Halfan_mav, marker='o', alpha=0.4)
Panel_fun_vil[0,0].set_title("Halfan in Mavimba", fontsize=6, y=1.0, x=.8, pad=-10)
Panel_fun_vil[0,0].tick_params(axis="y", labelsize=7)
Panel_fun_vil[0,1].plot('Month', 'Biting_rates_Fune', data=Kaindoa_mav, marker='o', color="orange", alpha=0.4)
Panel_fun_vil[0,1].set_title("Kaindoa in Mavimba", fontsize=6, y=1.0, x=.8, pad=-10)

Panel_fun_vil[1,0].plot('Month', 'Biting_rates_Fune', data=Halfan_kiv, marker='o', alpha=0.4)
Panel_fun_vil[1,0].set_title("Halfan in Kivukoni", fontsize=6, y=1.0, x=.8, pad=-10)
Panel_fun_vil[1,0].tick_params(axis="y", labelsize=7)
Panel_fun_vil[1,1].plot('Month', 'Biting_rates_Fune', data=Kaindoa_kiv, marker='o', color="orange", alpha=0.4)
Panel_fun_vil[1,1].set_title("Kaindoa in Kivukoni", fontsize=6, y=1.0, x=.8, pad=-10)

Panel_fun_vil[2,0].plot('Month', 'Biting_rates_Fune', data=Halfan_min, marker='o', alpha=0.4)
Panel_fun_vil[2,0].set_title("Halfan in Minepa", fontsize=6, y=1.0, x=.8, pad=-10)
Panel_fun_vil[2,0].tick_params(axis="x", labelsize=7, rotation = 45)
Panel_fun_vil[2,0].tick_params(axis="y", labelsize=7)
Panel_fun_vil[2,1].plot('Month', 'Biting_rates_Fune', data=Kaindoa_min, marker='o', color="orange", alpha=0.4)
Panel_fun_vil[2,1].set_title("Kaindoa in Minepa", fontsize=6, y=1.0, x=.8, pad=-10)
Panel_fun_vil[2,1].tick_params(axis="x", labelsize=7, rotation = 45)
Panel_fun_vil[2,1].tick_params(axis="y", labelsize=7)

for panel_fune in panel_fun.get_axes():
    panel_fune.label_outer()
panel_fun.supylabel('Number of mosquitoes per trap per night', fontsize=7)

plt.savefig('An. funestus per village.png', dpi=300)
plt.show()


#Ploting the panels of An. gambiae for both Halfan and Kaindoa data per village
panel_gam, Panel_gam_vil = plt.subplots(3,2)
panel_gam.suptitle("A panel of An. gambiae from Kaindoa's and Halfan's data")
Panel_gam_vil[0,0].plot('Month', 'Biting_rates_Gamb', data=Halfan_mav, marker='o', alpha=0.4)
Panel_gam_vil[0,0].set_title("Halfan in Mavimba", fontsize=6, y=1.0, x=.8, pad=-10)
Panel_gam_vil[0,0].tick_params(axis="y", labelsize=7)
Panel_gam_vil[0,1].plot('Month', 'Biting_rates_Gamb', data=Kaindoa_mav, marker='o', color="orange", alpha=0.4)
Panel_gam_vil[0,1].set_title("Kaindoa in Mavimba", fontsize=6, y=1.0, x=.8, pad=-10)

Panel_gam_vil[1,0].plot('Month', 'Biting_rates_Gamb', data=Halfan_kiv, marker='o', alpha=0.4)
Panel_gam_vil[1,0].set_title("Halfan in Kivukoni", fontsize=6, y=1.0, x=.8, pad=-10)
Panel_gam_vil[1,0].tick_params(axis="y", labelsize=7)
Panel_gam_vil[1,1].plot('Month', 'Biting_rates_Gamb', data=Kaindoa_kiv, marker='o', color="orange", alpha=0.4)
Panel_gam_vil[1,1].set_title("Kaindoa in Kivukoni", fontsize=6, y=1.0, x=.8, pad=-10)

Panel_gam_vil[2,0].plot('Month', 'Biting_rates_Gamb', data=Halfan_min, marker='o', alpha=0.4)
Panel_gam_vil[2,0].set_title("Halfan in Minepa", fontsize=6, y=1.0, x=.8, pad=-10)
Panel_gam_vil[2,0].tick_params(axis="x", labelsize=7, rotation = 45)
Panel_gam_vil[2,0].tick_params(axis="y", labelsize=7)
Panel_gam_vil[2,1].plot('Month', 'Biting_rates_Gamb', data=Kaindoa_min, marker='o', color="orange", alpha=0.4)
Panel_gam_vil[2,1].set_title("Kaindoa in Minepa", fontsize=6, y=1.0, x=.8, pad=-10)
Panel_gam_vil[2,1].tick_params(axis="x", labelsize=7, rotation = 45)
Panel_gam_vil[2,1].tick_params(axis="y", labelsize=7)

for panel_gamb in panel_gam.get_axes():
    panel_gamb.label_outer()
panel_gam.supylabel('Number of mosquitoes per trap per night', fontsize=7)

plt.savefig('An. gambiae per village.png', dpi=300)
plt.show()