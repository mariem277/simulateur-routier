import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/stats.csv")

for route in df['route'].unique():
    d = df[df['route'] == route]
    plt.plot(d['time_s']/60, d['n_veh'], label=f"{route} vehicles")
plt.xlabel("Time (minutes)")
plt.ylabel("Number of vehicles")
plt.legend()
plt.show()
