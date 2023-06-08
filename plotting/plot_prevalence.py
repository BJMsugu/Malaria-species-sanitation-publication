import pandas as pd  # calling pandas library
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

prevalence_data = pd.read_csv(
    "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_prevalence_target_arab.csv")  # Targeting An. arabiensis

# prevalence_data = pd.read_csv(
#     "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_prevalence_target_fune.csv")  # Targeting An. funestus
#
# prevalence_data = pd.read_csv(
#     "/Volumes/My_Space/Work/Github/malaria-larviciding/data/larvicide_prevalence_target_both.csv")  # Targeting An. funestus and An. arabiensis


prevalence_data['Start_Day'] = prevalence_data['Start_Day'].replace([0], "Baseline")
prevalence_data['Start_Day'] = prevalence_data['Start_Day'].replace([100], "Day 100")
prevalence_data['Start_Day'] = prevalence_data['Start_Day'].replace([150], "Day 150")
prevalence_data['Start_Day'] = prevalence_data['Start_Day'].replace([200], "Day 200")

prevalence_data['bottom_std'] = prevalence_data['RDT Prevalence'] - prevalence_data['RDT Prevalence_std']
prevalence_data['top_std'] = prevalence_data['RDT Prevalence'] + prevalence_data['RDT Prevalence_std']

larv_dec7 = prevalence_data[(prevalence_data['Decay'] == 7) | (prevalence_data['Decay'] == 0)]
larv_dec7_cov05 = larv_dec7[(larv_dec7['Coverage'] == 0.5) | (larv_dec7['Coverage'] == 0)]
larv_dec7_cov07 = larv_dec7[(larv_dec7['Coverage'] == 0.7) | (larv_dec7['Coverage'] == 0)]
larv_dec7_cov09 = larv_dec7[(larv_dec7['Coverage'] == 0.9) | (larv_dec7['Coverage'] == 0)]

larv_dec14 = prevalence_data[(prevalence_data['Decay'] == 14) | (prevalence_data['Decay'] == 0)]
larv_dec14_cov05 = larv_dec14[(larv_dec14['Coverage'] == 0.5) | (larv_dec14['Coverage'] == 0)]
larv_dec14_cov07 = larv_dec14[(larv_dec14['Coverage'] == 0.7) | (larv_dec14['Coverage'] == 0)]
larv_dec14_cov09 = larv_dec14[(larv_dec14['Coverage'] == 0.9) | (larv_dec14['Coverage'] == 0)]

larv_dec21 = prevalence_data[(prevalence_data['Decay'] == 21) | (prevalence_data['Decay'] == 0)]
larv_dec21_cov05 = larv_dec21[(larv_dec21['Coverage'] == 0.5) | (larv_dec21['Coverage'] == 0)]
larv_dec21_cov07 = larv_dec21[(larv_dec21['Coverage'] == 0.7) | (larv_dec21['Coverage'] == 0)]
larv_dec21_cov09 = larv_dec21[(larv_dec21['Coverage'] == 0.9) | (larv_dec21['Coverage'] == 0)]

fig = plt.figure(figsize=(20, 15))
fig.subplots_adjust(hspace=0.4, wspace=0.4)
fig.tight_layout(h_pad=2)

ax = fig.add_subplot(3, 3, 1)
groups = set(larv_dec7_cov05["Start_Day"])
sns.lineplot(data=larv_dec7_cov05, x="Time", y="RDT Prevalence", hue="Start_Day", ax=ax,
             hue_order=["Baseline", "Day 100", "Day 150", "Day 200"])
for group in groups:
    ax.fill_between(x=larv_dec7_cov05.loc[larv_dec7_cov05["Start_Day"] == group, "Time"],
                    y1=larv_dec7_cov05.loc[larv_dec7_cov05["Start_Day"] == group, "bottom_std"],
                    y2=larv_dec7_cov05.loc[larv_dec7_cov05["Start_Day"] == group, "top_std"], alpha=0.2)
plt.legend([], [], frameon=False)
plt.xticks(np.arange(min(prevalence_data['Time']), max(prevalence_data['Time']) + 100, 100), rotation=45)
plt.xlim(0, 1095)
plt.ylim(-0.0075, 1)
plt.xlabel('')
plt.title("50% coverage with 7 days lasting larvicide")
plt.plot()

ax = fig.add_subplot(3, 3, 2)
groups = set(larv_dec7_cov07["Start_Day"])
sns.lineplot(data=larv_dec7_cov07, x="Time", y="RDT Prevalence", hue="Start_Day", ax=ax,
             hue_order=["Baseline", "Day 100", "Day 150", "Day 200"])
for group in groups:
    ax.fill_between(x=larv_dec7_cov07.loc[larv_dec7_cov07["Start_Day"] == group, "Time"],
                    y1=larv_dec7_cov07.loc[larv_dec7_cov07["Start_Day"] == group, "bottom_std"],
                    y2=larv_dec7_cov07.loc[larv_dec7_cov07["Start_Day"] == group, "top_std"], alpha=0.2)
plt.legend([], [], frameon=False)
plt.xticks(np.arange(min(prevalence_data['Time']), max(prevalence_data['Time']) + 100, 100), rotation=45)
plt.xlim(0, 1095)
plt.ylim(-0.0075, 1)
plt.xlabel('')
plt.title("70% coverage with 7 days lasting larvicide")

ax = fig.add_subplot(3, 3, 3)
groups = set(larv_dec7_cov09["Start_Day"])
sns.lineplot(data=larv_dec7_cov09, x="Time", y="RDT Prevalence", hue="Start_Day", ax=ax,
             hue_order=["Baseline", "Day 100", "Day 150", "Day 200"])
for group in groups:
    ax.fill_between(x=larv_dec7_cov09.loc[larv_dec7_cov09["Start_Day"] == group, "Time"],
                    y1=larv_dec7_cov09.loc[larv_dec7_cov09["Start_Day"] == group, "bottom_std"],
                    y2=larv_dec7_cov09.loc[larv_dec7_cov09["Start_Day"] == group, "top_std"], alpha=0.2)
plt.legend([], [], frameon=False)
plt.xticks(np.arange(min(prevalence_data['Time']), max(prevalence_data['Time']) + 100, 100), rotation=45)
plt.xlim(0, 1095)
plt.ylim(-0.0075, 1)
plt.xlabel('')
plt.title("90% coverage with 7 days lasting larvicide")

ax = fig.add_subplot(3, 3, 4)
groups = set(larv_dec14_cov05["Start_Day"])
sns.lineplot(data=larv_dec14_cov05, x="Time", y="RDT Prevalence", hue="Start_Day", ax=ax,
             hue_order=["Baseline", "Day 100", "Day 150", "Day 200"])
for group in groups:
    ax.fill_between(x=larv_dec14_cov05.loc[larv_dec14_cov05["Start_Day"] == group, "Time"],
                    y1=larv_dec14_cov05.loc[larv_dec14_cov05["Start_Day"] == group, "bottom_std"],
                    y2=larv_dec14_cov05.loc[larv_dec14_cov05["Start_Day"] == group, "top_std"], alpha=0.2)
plt.legend([], [], frameon=False)
plt.xticks(np.arange(min(prevalence_data['Time']), max(prevalence_data['Time']) + 100, 100), rotation=45)
plt.xlim(0, 1095)
plt.ylim(-0.0075, 1)
plt.xlabel('')
plt.title("50% coverage with 14 days lasting larvicide")

ax = fig.add_subplot(3, 3, 5)
groups = set(larv_dec14_cov07["Start_Day"])
sns.lineplot(data=larv_dec14_cov07, x="Time", y="RDT Prevalence", hue="Start_Day", ax=ax,
             hue_order=["Baseline", "Day 100", "Day 150", "Day 200"])
for group in groups:
    ax.fill_between(x=larv_dec14_cov07.loc[larv_dec14_cov07["Start_Day"] == group, "Time"],
                    y1=larv_dec14_cov07.loc[larv_dec14_cov07["Start_Day"] == group, "bottom_std"],
                    y2=larv_dec14_cov07.loc[larv_dec14_cov07["Start_Day"] == group, "top_std"], alpha=0.2)
plt.legend([], [], frameon=False)
plt.xticks(np.arange(min(prevalence_data['Time']), max(prevalence_data['Time']) + 100, 100), rotation=45)
plt.xlim(0, 1095)
plt.ylim(-0.0075, 1)
plt.xlabel('')
plt.title("70% coverage with 14 days lasting larvicide")

ax = fig.add_subplot(3, 3, 6)
groups = set(larv_dec14_cov09["Start_Day"])
sns.lineplot(data=larv_dec14_cov09, x="Time", y="RDT Prevalence", hue="Start_Day", ax=ax,
             hue_order=["Baseline", "Day 100", "Day 150", "Day 200"])
for group in groups:
    ax.fill_between(x=larv_dec14_cov09.loc[larv_dec14_cov09["Start_Day"] == group, "Time"],
                    y1=larv_dec14_cov09.loc[larv_dec14_cov09["Start_Day"] == group, "bottom_std"],
                    y2=larv_dec14_cov09.loc[larv_dec14_cov09["Start_Day"] == group, "top_std"], alpha=0.2)
ax.legend(loc='center left', bbox_to_anchor=(1, 0.5), title="$\\bf{Intervention\ start\ day}$")
plt.xticks(np.arange(min(prevalence_data['Time']), max(prevalence_data['Time']) + 100, 100), rotation=45)
plt.xlim(0, 1095)
plt.ylim(0, 1)
plt.xlabel('')
plt.title("90% coverage with 14 days lasting larvicide")

ax = fig.add_subplot(3, 3, 7)
groups = set(larv_dec21_cov05["Start_Day"])
sns.lineplot(data=larv_dec21_cov05, x="Time", y="RDT Prevalence", hue="Start_Day", ax=ax,
             hue_order=["Baseline", "Day 100", "Day 150", "Day 200"])
for group in groups:
    ax.fill_between(x=larv_dec21_cov05.loc[larv_dec21_cov05["Start_Day"] == group, "Time"],
                    y1=larv_dec21_cov05.loc[larv_dec21_cov05["Start_Day"] == group, "bottom_std"],
                    y2=larv_dec21_cov05.loc[larv_dec21_cov05["Start_Day"] == group, "top_std"], alpha=0.2)
plt.legend([], [], frameon=False)
plt.xticks(np.arange(min(prevalence_data['Time']), max(prevalence_data['Time']) + 100, 100), rotation=45)
plt.xlim(0, 1095)
plt.ylim(-0.0075, 1)
plt.xlabel('')
plt.title("50% coverage with 21 days lasting larvicide")

ax = fig.add_subplot(3, 3, 8)
groups = set(larv_dec21_cov07["Start_Day"])
sns.lineplot(data=larv_dec21_cov07, x="Time", y="RDT Prevalence", hue="Start_Day", ax=ax,
             hue_order=["Baseline", "Day 100", "Day 150", "Day 200"])
for group in groups:
    ax.fill_between(x=larv_dec21_cov07.loc[larv_dec21_cov07["Start_Day"] == group, "Time"],
                    y1=larv_dec21_cov07.loc[larv_dec21_cov07["Start_Day"] == group, "bottom_std"],
                    y2=larv_dec21_cov07.loc[larv_dec21_cov07["Start_Day"] == group, "top_std"], alpha=0.2)
plt.legend([], [], frameon=False)
plt.xticks(np.arange(min(prevalence_data['Time']), max(prevalence_data['Time']) + 100, 100), rotation=45)
plt.xlim(0, 1095)
plt.ylim(-0.0075, 1)
plt.xlabel('')
plt.title("70% coverage with 21 days lasting larvicide")

ax = fig.add_subplot(3, 3, 9)
groups = set(larv_dec21_cov09["Start_Day"])
sns.lineplot(data=larv_dec21_cov09, x="Time", y="RDT Prevalence", hue="Start_Day", ax=ax,
             hue_order=["Baseline", "Day 100", "Day 150", "Day 200"])
for group in groups:
    ax.fill_between(x=larv_dec21_cov09.loc[larv_dec21_cov09["Start_Day"] == group, "Time"],
                    y1=larv_dec21_cov09.loc[larv_dec21_cov09["Start_Day"] == group, "bottom_std"],
                    y2=larv_dec21_cov09.loc[larv_dec21_cov09["Start_Day"] == group, "top_std"], alpha=0.2)
plt.legend([], [], frameon=False)
plt.xticks(np.arange(min(prevalence_data['Time']), max(prevalence_data['Time']) + 100, 100), rotation=45)
plt.xlim(0, 1095)
plt.ylim(-0.0075, 1)
plt.xlabel('')
plt.title("90% coverage with 21 days lasting larvicide")

plt.savefig('9. Prevalence (RDT) - Targeting An. arabiensis.png', dpi=300)
# plt.savefig('10. Prevalence (RDT) - Targeting An. funestus.png', dpi=300)
# plt.savefig('11. Prevalence (RDT) - Targeting both An. funestus and An. arabiensis.png', dpi=300)

plt.show()
