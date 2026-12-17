import math

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as tck
import numpy as np
import pandas as pd
import datetime

df = pd.DataFrame()
fig, ax = plt.subplots(3,1)

for i in range(1998, 2025):
    filename = f'./Solar_Wind_Data/SolarWind_FORMAT1_{i}.csv'
    temp_df = pd.read_csv(filename)
    datetimeVals = (pd.to_datetime(temp_df["Datetime"], format='%Y-%m-%d %H:%M:%S.%f'))

    H_DENSITY = temp_df['H+_DENSITY']
    H_SPEED = temp_df['H+_SPEED']
    Bz = temp_df['B_GSM_Z']

    df = pd.concat([df, temp_df], ignore_index=True)

    y1, y2, y3 = Bz, H_DENSITY, H_SPEED

    df.add(temp_df)

    print(f'nan values for Bz:',temp_df['B_GSM_Z'].isna().sum())
    print("Bz Mean:", temp_df["B_GSM_Z"].mean())
    print("Bz Median:", temp_df["B_GSM_Z"].median())
    print("Bz STDEV:", temp_df["B_GSM_Z"].std(), end='\n\n')

    print(f'nan values for H+ DENSITY:',temp_df['H+_DENSITY'].isna().sum())
    print("H+ DENSITY Mean:", temp_df["H+_DENSITY"].mean())
    print("H+ DENSITY Median:", temp_df["H+_DENSITY"].median())
    print("H+ DENSITY STDEV:", temp_df["H+_DENSITY"].std(), end='\n\n')

    print(f'nan values for H+ SPEED:',temp_df['H+_SPEED'].isna().sum())
    print("H+ SPEED Mean:", temp_df["H+_SPEED"].mean())
    print("H+ SPEED Median:", temp_df["H+_SPEED"].median())
    print("H+ SPEED STDEV:", temp_df["H+_SPEED"].std())


df.to_csv("./Solar_Wind_Data/SolarWind_FORMAT1_COMBINED.csv", index=False)
#     ax[0].plot(datetimeVals, y1); ax[0].set_title("Bz")
#     ax[1].plot(datetimeVals, y2); ax[1].set_title("H+_Density")
#     ax[2].plot(datetimeVals, y3); ax[2].set_title("H+_Speed")

#     ax[0].xaxis.set_major_locator(mdates.MonthLocator(interval=1))
#     ax[0].xaxis.set_major_formatter(mdates.DateFormatter('%b'))
#     ax[0].yaxis.set_minor_locator(tck.AutoMinorLocator())
#     ax[0].set_xlabel("Months")
#     ax[0].set_ylabel("Bz Magnetic Field(nT)")

#     ax[1].xaxis.set_major_locator(mdates.MonthLocator(interval=1))
#     ax[1].xaxis.set_major_formatter(mdates.DateFormatter('%b'))
#     ax[1].yaxis.set_minor_locator(tck.AutoMinorLocator())
#     ax[1].set_ylim(bottom=0)
#     ax[1].set_ylabel("H+ Density (cm^-3)")
#     ax[1].set_xlabel("Months")

#     ax[2].xaxis.set_major_locator(mdates.MonthLocator(interval=1))
#     ax[2].xaxis.set_major_formatter(mdates.DateFormatter('%b'))
#     ax[2].yaxis.set_minor_locator(tck.AutoMinorLocator())
#     ax[2].set_ylim(bottom=0)
#     ax[2].set_ylabel("H+ Speed (km/s)")
#     ax[2].set_xlabel("Months")

# plt.tight_layout()
# plt.show()

