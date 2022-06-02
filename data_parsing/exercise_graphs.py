# EXERCISE Graphs - Plotting graphs
# Using data from Halfan's (2016) and Kaindoa's (2017) paper plot different graphs to represent the data.

import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt

# first import the given dataset
Halfan_data = pd.read_csv('Halfan_Dataset.csv')  # importing dataset
Kaindoa_data = pd.read_csv('Kaindoa_Dataset.csv')  # importing dataset

# Extracting and summarizing Halfan's dataset to get monthly biting rates for two vectors
Halfan_data_sum = Halfan_data.groupby(['Month']).mean()[['An.funestus', 'An.gambiae']]  # Get monthly biting rates
Halfan_data_summary = Halfan_data_sum.reset_index()

Halfan_data_summary.rename(columns={'An.funestus': 'Biting_rates_Fune', 'An.gambiae': 'Biting_rates_Gamb'},
                           inplace=True)  # Rename biting rates variables

Halfan_data_summary["Month"].replace(
    {"Feb.15": "February", "Mar.15": "March", "Apr.15": "April", "May.15": "May", "Jul.15": "July",
     "Aug.15": "August", "Sept.15": "September", "Oct.15": "October", "Nov.15": "November",
     "Dec.15": "December", "Jan.16": "January"}, inplace=True)  # Rename names of the months


June_data = {'Month': 'June', 'Biting_rates_Fune': 0, 'Biting_rates_Gamb': 0}
Halfan_data_summary = Halfan_data_summary.append(June_data, ignore_index = True)

Halfan_data_summary.reindex(["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
                             "November", "December"])

print(Halfan_data_summary)

# Extract monthly biting rates from Kaindoa's data
Kaindoa_data_summary = Kaindoa_data[["Month", "Biting_rates_Fune", "Biting_rates_Gamb"]]
print(Kaindoa_data_summary)

# Plotting a time series graph of An. funestus from Halfan's data
Fun_halfan = Halfan_data_summary["Biting_rates_Fune"]
Month_halfan = Halfan_data_summary["Month"]
plt.plot(Month_halfan, Fun_halfan)
plt.title("Biting rates of An. funestus from Halfan's data")
plt.show()

# Plotting a time series graph of An. funestus from Kaindoa's data
Fun_kaindoa = Kaindoa_data_summary["Biting_rates_Fune"]
Month_kaindoa = Kaindoa_data_summary["Month"]
plt.plot(Month_kaindoa, Fun_kaindoa)
plt.title("Biting rates of An. funestus from Kaindoa's data")
plt.show()


# Plotting a time series graph of An. gambiae from Halfan's data
Gamb_halfan = Halfan_data_summary["Biting_rates_Gamb"]
plt.plot(Month_halfan, Gamb_halfan)
plt.title("Biting rates of An. gambiae from Halfan's data")
plt.show()

# Plotting a time series graph of An. gambiae from Kaindoa's data
Gamb_kaindoa = Kaindoa_data_summary["Biting_rates_Gamb"]
plt.plot(Month_kaindoa, Gamb_kaindoa)
plt.title("Biting rates of An. gambiae from Kaindoa's data")
plt.show()

# Plotting a time series graph of An. funestus from Kaindoa's and Halfan's data in the same plot
plt.stackplot(Month_kaindoa,Fun_halfan, Fun_kaindoa, labels=["Halfan's data","Kaindoa's data"])
plt.legend(loc='upper left')
plt.show()


# Plotting a time series graph of An. gambiae from Kaindoa's and Halfan's data in the same plot
plt.stackplot(Month_kaindoa,Gamb_halfan, Gamb_kaindoa, labels=["Halfan's data","Kaindoa's data"])
plt.legend(loc='upper left')
plt.show()
