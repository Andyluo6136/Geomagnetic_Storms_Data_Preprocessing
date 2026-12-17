import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as tck
import numpy as np
import pandas as pd
import datetime
from statsmodels.graphics.tsaplots import plot_acf
fig, ax = plt.subplots(3,1)
df = pd.read_csv("./Solar_Wind_Data/SolarWind_FORMAT1_COMBINED.csv")

df["Datetime"] = pd.to_datetime(df["Datetime"])
H_DENSITY = df['H+_DENSITY']
H_SPEED = df['H+_SPEED']
Bz = df['B_GSM_Z']

y1, y2, y3 = Bz, H_DENSITY, H_SPEED
ax[0].plot(df["Datetime"], y1); ax[0].set_title("Bz")
ax[1].plot(df["Datetime"], y2); ax[1].set_title("H+_Density")
ax[2].plot(df["Datetime"], y3); ax[2].set_title("H+_Speed")

ax[0].xaxis.set_major_locator(mdates.YearLocator(3))
ax[0].set_xlabel("Time")
ax[0].set_ylabel("Bz Magnetic Field(nT)")

ax[1].xaxis.set_major_locator(mdates.YearLocator(3))
ax[1].yaxis.set_minor_locator(tck.AutoMinorLocator())
ax[1].set_ylim(bottom=0)
ax[1].set_ylabel("H+ Density (cm^-3)")
ax[1].set_xlabel("Time")

ax[2].xaxis.set_major_locator(mdates.YearLocator(3))
ax[2].yaxis.set_minor_locator(tck.AutoMinorLocator())
ax[2].set_ylim(bottom=0)
ax[2].set_ylabel("H+ Speed (km/s)")
ax[2].set_xlabel("Time")

plt.tight_layout()
plt.savefig("Solar_Wind_Data/Vizualization_of_Components_Over_Time")
plt.show()