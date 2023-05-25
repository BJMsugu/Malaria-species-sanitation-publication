import pandas as pd  # calling pandas library
import numpy as np
import matplotlib.pyplot as plt
import calendar
from datetime import datetime

simulated_data = pd.read_csv \
    ("/Volumes/My_Space/Work/Github/malaria-larviciding/data/larviciding_prevalence.csv")  # importing dataset

simulated_data.drop(simulated_data[(simulated_data['Start_Day'] != 0)].index,
                    inplace=True)  # removes all non-baseline data

sim_data_first_year = simulated_data.head(365)

sim_data_first_year['year'] = 2021
sim_data_first_year["Time2"] = sim_data_first_year["Time"] + 1
sim_data_first_year["combined_year_day"] = sim_data_first_year["year"]*1000 + sim_data_first_year["Time2"]
sim_data_first_year["date"] = pd.to_datetime(sim_data_first_year["combined_year_day"], format = "%Y%j")
sim_data_first_year['Month'] = sim_data_first_year['date'].dt.month
# sim_data_first_year.loc[:'Month'] = sim_data_first_year['date'].dt.month

sim_data_first_year = sim_data_first_year.groupby(['Month']).sum()[['Daily Bites']]  # Get monthly biting rates
sim_data_first_year = sim_data_first_year.reset_index()

sim_data_first_year = sim_data_first_year.sort_values(by=['Month'])

sim_data_first_year["Month2"] = sim_data_first_year["Month"] \
    .apply(lambda x: calendar.month_abbr[x])  # Converting months abbreviations to numbers


Kaindoa_data_aggreg = pd.read_csv('/Volumes/My_Space/Work/Github/malaria-larviciding/data_parsing/Kaindoa_Dataset aggreagates.csv')

#Ploting the HBR, SR and EIR of An. funestus and An. arabiensis
biting_rates, sim_vs_field = plt.subplots(2,1)

sim_vs_field[0].plot('Month2', 'Daily Bites', data=sim_data_first_year, marker='o', color="orange", alpha=0.4)
sim_vs_field[0].set_title("Human biting rate from simulated data", fontsize=6, y=1.0, x=0.5, pad=-10)
sim_vs_field[0].tick_params(axis="y", labelsize=7)

sim_vs_field[1].plot('Month', 'Biting_rates_Fune_month', data=Kaindoa_data_aggreg, marker='o', color="orange", alpha=0.4)
sim_vs_field[1].set_title("Human biting rate from Kaindoa's data", fontsize=6, y=1.0, x=0.5, pad=-10)
sim_vs_field[1].tick_params(axis="x", labelsize=7, rotation = 45)
sim_vs_field[1].tick_params(axis="y", labelsize=7)

for this_EIR_sporo_panel in biting_rates.get_axes():
    this_EIR_sporo_panel.label_outer()
biting_rates.suptitle("HBR from simulated and Kaindoa's data")

plt.savefig("HBR simulated Vs Kaindoa's data.png", dpi=300)
plt.show()


