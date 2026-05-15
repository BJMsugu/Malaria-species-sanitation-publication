import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd  # calling pandas library
import numpy as np
from matplotlib.ticker import PercentFormatter

##Data from real experiment conducted
experiment_data = pd.read_csv("/Volumes/My_Space/Work/Projects/3. PhD/Research activities/5. Mathematical modeling/Analysis/daily_reductions.csv")




# VectoBac_data = experiment_data[(experiment_data['formulation.x'] == "VectoBac")]
# Griselesf_data = experiment_data[(experiment_data['formulation.x'] == "Griselesf")]
VectoBac_data = experiment_data[(experiment_data['formulation.x'] == "VectoBac")]
VectoMax_data = experiment_data[(experiment_data['formulation.x'] == "VectoMax")]


############################################################################################################################################################
##   For VectoMax
############################################################################################################################################################

# Add a new column with the modified labels
VectoMax_data['Day'] = 'Day ' + VectoMax_data['time_after_treatment'] .astype(str)

# Assuming VectoMax_data is your DataFrame
def extract_day_number(day_label):
    return int(day_label.split()[-1])  # Extract the numeric part of the label

VectoMax_data['Day_number'] = VectoMax_data['Day'].apply(extract_day_number)

# Sort by the extracted day number
VectoMax_data = VectoMax_data.sort_values(by='Day_number')

# Drop the temporary 'Day_number' column if needed
VectoMax_data.drop(columns=['Day_number'], inplace=True)

##Data for curves to be used in Waning effect
# Define the constant and exponential decay values
constant_Max = [.827] * 5
exponential_Max = [.827 * np.exp(-t / 1) for t in range(0, 6)]

# Combine constant and exponential decay values
total_Max = constant_Max + exponential_Max

# Create a list of indices
indices_Max = np.arange(len(total_Max)) + 1  # Equivalent to range(len(total))

# Create a DataFrame with columns "index" and "total"
WaningEffect_data_Max = pd.DataFrame({"index": indices_Max, "total": total_Max})
WaningEffect_data_Max['Day'] = 'Day ' + WaningEffect_data_Max['index'] .astype(str)

############################################################################################################################################################
##   For VectoBac
############################################################################################################################################################

# Add a new column with the modified labels
VectoBac_data['Day'] = 'Day ' + VectoBac_data['time_after_treatment'] .astype(str)

VectoBac_data['Day_number'] = VectoBac_data['Day'].apply(extract_day_number)

# Sort by the extracted day number
VectoBac_data = VectoBac_data.sort_values(by='Day_number')

# Drop the temporary 'Day_number' column if needed
VectoBac_data.drop(columns=['Day_number'], inplace=True)


##Data for curves to be used in Waning effect
# Define the constant and exponential decay values
constant_Bac = [.559] * 0
exponential_Bac = [.559 * np.exp(-t / 1.8) for t in range(0, 11)]

# Combine constant and exponential decay values
total_Bac = constant_Bac + exponential_Bac

# Create a list of indices
indices_Bac = np.arange(len(total_Bac)) + 1  # Equivalent to range(len(total))

# Create a DataFrame with columns "index" and "total"
WaningEffect_data_Bac = pd.DataFrame({"index": indices_Bac, "total": total_Bac})
WaningEffect_data_Bac['Day'] = 'Day ' + WaningEffect_data_Bac['index'] .astype(str)
############################################################################################################################################################

WaningEffect_data_Bac.to_csv(f'WaningEffect_data_Bac.csv', index=False, header=True)

# Create a figure with two subplots (panels)

unique_days_Max = VectoMax_data['Day'].unique()
unique_days_Bac = VectoBac_data['Day'].unique()

# Create a figure with two subplots (panels)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 9))

# First subplot (VectoMax)
sns.lineplot(x="Day", y="reduction", data=VectoMax_data, label="VectoMax", ax=ax1, color='#6e6e6e')
sns.lineplot(x='Day', y='total', data=WaningEffect_data_Max, label='Waning effect for the model', ax=ax1, color='#FF8D21')
ax1.set_ylabel("Reduction in numbers of larvae", size=20, fontweight="bold")
ax1.set_xlabel("")  # Remove x-axis label
ax1.set_xticks(unique_days_Max)  # Set custom x-axis tick positions
ax1.set_xticklabels(unique_days_Max, rotation=90, ha='center', fontsize=17, weight='bold')  # Rotate x-axis labels by 90 degrees
ax1.set_yticklabels(ax1.get_yticks(), size=17, weight='bold')
ax1.set_title("VectoMax and Waning Effect", fontsize=17, weight='bold')  # Add title to the first subplot
# Set custom y-axis tick positions (10% intervals)
custom_ticks = [0.2 * i for i in range(6)]  # 0.1, 0.2, ..., 1.0
ax1.set_yticks(custom_ticks)
ax1.yaxis.set_major_formatter(PercentFormatter(1.0))  # Set 1.0 as the maximum value for 100%


# Second subplot (WaningEffect)
sns.lineplot(x="Day", y="reduction", data=VectoBac_data, label="VectoBac", ax=ax2, color='#6e6e6e')
sns.lineplot(x='Day', y='total', data=WaningEffect_data_Bac, label='Waning effect for the model', ax=ax2, color='#FF8D21')
ax2.set_ylabel('')
ax2.set_xlabel('')  # Set x-axis label
ax2.set_xticks(unique_days_Bac)  # Set custom x-axis tick positions
ax2.set_xticklabels(unique_days_Bac, rotation=90, ha='center', fontsize=17, weight='bold')  # Rotate x-axis labels by 45 degrees
ax2.set_yticks(custom_ticks)
ax2.set_yticklabels([])  # Remove y-axis tick labels for ax2
ax2.set_title("VectoBac and Waning Effect", fontsize=17, weight='bold')  # Add title to the second subplot



# Add legend
ax1.legend(fontsize=13)
ax2.legend(fontsize=13)

# Save the figure
plt.savefig('Figure 3. Pooled daily efficacy of VectoMax and VectoBac.svg', bbox_inches='tight')

# Show the plot
plt.show()