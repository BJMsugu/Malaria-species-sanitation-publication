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
Halfan_data_sum = Halfan_data.groupby(['Month']).mean()[['An.funestus', 'An.gambiae']]  # Get monthly biting rates
Halfan_data_summary = Halfan_data_sum.reset_index()

Halfan_data_summary.rename(columns={'An.funestus': 'Biting_rates_Fune', 'An.gambiae': 'Biting_rates_Gamb'},
                           inplace=True)  # Rename biting rates variables

# June_data = {'Month': 'Jun', 'Biting_rates_Fune': "", 'Biting_rates_Gamb': ""}
# Halfan_data_summary = Halfan_data_summary.append(June_data, ignore_index=True)

# Halfan_data_summary["Month"] = Halfan_data_summary["Month"].apply(
#     lambda x: x.split(".")[0])  # Rename names of the months

Halfan_data_summary["Month"] = Halfan_data_summary["Month"].apply(
    lambda x: x[: 3])  # Making sure all months are properly abbreviated to only three letters

Halfan_data_summary["Month"] = Halfan_data_summary["Month"] \
    .apply(lambda x: list(calendar.month_abbr).index(x))  # Converting months abbreviations to numbers

Halfan_data_summary = (Halfan_data_summary.set_index("Month").reindex(range(1, 13))
                       .reset_index())

Halfan_data_summary["Biting_rates_Fune"] = (Halfan_data_summary["Biting_rates_Fune"]  # filling missing variables
                                            .ffill() + Halfan_data_summary["Biting_rates_Fune"].bfill()) / 2

Halfan_data_summary["Biting_rates_Gamb"] = (Halfan_data_summary["Biting_rates_Gamb"]  # filling missing variables
                                            .ffill() + Halfan_data_summary["Biting_rates_Gamb"].bfill()) / 2


Halfan_data_summary["Month"] = Halfan_data_summary["Month"] \
    .apply(lambda x: calendar.month_abbr[x])  # Converting months abbreviations to numbers


# Halfan_data_summary["Month"].replace(
#     {"Feb.15": "February", "Mar.15": "March", "Apr.15": "April", "May.15": "May", "Jul.15": "July",
#      "Aug.15": "August", "Sept.15": "September", "Oct.15": "October", "Nov.15": "November",
#      "Dec.15": "December", "Jan.16": "January"}, inplace=True)  # Rename names of the months

# Halfan_data_summary = Halfan_data_summary.sort_values(by=['Month'])


# Extract monthly biting rates from Kaindoa's data
Kaindoa_data_summary = Kaindoa_data[["Month", "Biting_rates_Fune", "Biting_rates_Gamb"]]

Kaindoa_data_summary["Month"] = Kaindoa_data_summary["Month"].apply(
    lambda x: x[: 3])  # Making sure all months are properly abbreviated to only three letters

# Kaindoa_data_summary["Month"] = Kaindoa_data_summary["Month"]\
#     .apply(lambda x: list(calendar.month_abbr).index(x))

# Plotting a time series graph of An. funestus from Halfan's data
Fun_halfan = Halfan_data_summary["Biting_rates_Fune"]
Month_halfan = Halfan_data_summary["Month"]
Halfan_Fune_Plot = plt.plot(Month_halfan, Fun_halfan)
Halfan_Fune_Plot = plt.title("Biting rates of An. funestus from Halfan's data")
plt.show()

# Plotting a time series graph of An. funestus from Kaindoa's data
Fun_kaindoa = Kaindoa_data_summary["Biting_rates_Fune"]
Month_kaindoa = Kaindoa_data_summary["Month"]
Kaindoa_Fune_Plot = plt.plot(Month_kaindoa, Fun_kaindoa)
Kaindoa_Fune_Plot = plt.title("Biting rates of An. funestus from Kaindoa's data")
plt.show()

# Plotting a time series graph of An. gambiae from Halfan's data
Gamb_halfan = Halfan_data_summary["Biting_rates_Gamb"]
Halfan_Gamb_Plot = plt.plot(Month_halfan, Gamb_halfan)
Halfan_Gamb_Plot = plt.title("Biting rates of An. gambiae from Halfan's data")
plt.show()

# Plotting a time series graph of An. gambiae from Kaindoa's data
Gamb_kaindoa = Kaindoa_data_summary["Biting_rates_Gamb"]
Kaindoa_Gamb_Plot = plt.plot(Month_kaindoa, Gamb_kaindoa)
Kaindoa_Gamb_Plot = plt.title("Biting rates of An. gambiae from Kaindoa's data")
plt.show()

# Plotting a time series graph of An. funestus and An. gambiae from Halfan's data in the same plot
Halfan_FunGamb_Plot = plt.stackplot(Month_halfan, Fun_halfan, Gamb_halfan, labels=["An. funestus", "An. gambiae"])
Halfan_FunGamb_Plot = plt.title("Biting rates of An. funestus and An. gambiae from Halfan's data")
Halfan_FunGamb_Plot = plt.legend(loc='upper left')
plt.show()

# Plotting a time series graph of An. funestus and An. gambiae from Kaindoa's data in the same plot
Kaindoa_FunGamb_Plot = plt.stackplot(Month_kaindoa, Fun_kaindoa, Gamb_kaindoa, labels=["An. funestus", "An. gambiae"])
Kaindoa_FunGamb_Plot = plt.title("Biting rates of An. funestus and An. gambiae from Kaindoa's data")
Kaindoa_FunGamb_Plot = plt.legend(loc='upper left')
plt.show()


# Plotting a time series graph of An. funestus from Kaindoa's and Halfan's data in the same plot
HalKai_Fune_Plot = plt.stackplot(Month_kaindoa, Fun_halfan, Fun_kaindoa, labels=["Halfan's data", "Kaindoa's data"])
HalKai_Fune_Plot = plt.title("Biting rates of An. funestus from both Halfan's and Kaindoa's data")
HalKai_Fune_Plot = plt.legend(loc='upper left')
plt.show()

# Plotting a time series graph of An. gambiae from Kaindoa's and Halfan's data in the same plot
HalKai_Gamb_Plot = plt.stackplot(Month_kaindoa, Gamb_halfan, Gamb_kaindoa, labels=["Halfan's data", "Kaindoa's data"])
HalKai_Gamb_Plot = plt.title("Biting rates of An. gambiae from both Halfan's and Kaindoa's data")
HalKai_Gamb_Plot = plt.legend(loc='upper left')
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
plt.show()

# Plotting a panel of time series graph of An. funestus and An. gambiae from Kaindoa's data
panel_4, Panel_FuneGamb_kaindoa = plt.subplots(2)
panel_4.suptitle("A panel of An. funestus and An. gambiae from Kaindoa's data")
Panel_FuneGamb_kaindoa[0].plot(Month_halfan, Fun_halfan)
Panel_FuneGamb_kaindoa[0].set_title("An. funestus")
Panel_FuneGamb_kaindoa[1].plot(Month_halfan, Gamb_halfan)
Panel_FuneGamb_kaindoa[1].set_title("An. gambiae")
for panel_gamb in panel_4.get_axes():
    panel_gamb.label_outer()
plt.show()
