import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as tck
import numpy as np
import pandas as pd
import datetime

year = 2000

# df = pd.read_csv(filename)
# print(df.isna().sum())

# df = df.dropna(subset=['X','Y'])
# YEAR = df['YEAR'].tolist()
# MONTH = df['MONTH'].tolist()
# DAY = df['DAY'].tolist()
# HOUR = df['HOUR'].tolist()
# x = df["X"].tolist()
# y = df["Y"].tolist()
# HRIndex = np.maximum(x,y)

# MEAN = np.mean(HRIndex)
# STD_DEV = np.std(HRIndex)
# MEDIAN = np.median(HRIndex)
# datetimeVals = []
# for i in range(len(YEAR)):
#     datetimeVals.append(datetime.datetime(year=YEAR[i], month=MONTH[i], day=DAY[i], hour=HOUR[i]))

# fig, ax = plt.subplots()
# ax.bar(datetimeVals, HRIndex)
# plt.xlabel("Months")
# plt.ylabel("Hourly Range Index")
# plt.title(f"Plot of {filename.split("/")[-1][:-4]}")

# ax.xaxis.set_major_locator(mdates.MonthLocator(interval=1))
# ax.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
# ax.yaxis.set_minor_locator(tck.AutoMinorLocator())

# print("Mean of HRI:", MEAN)
# print("Median of HRI:", MEDIAN)
# print("Sample Standard Deviation:", STD_DEV)
# plt.show()

colours = ["darkorange", "green", "royalblue"]
fig1, ax1 = plt.subplots(3,1, layout='constrained')
fig2, ax2 = plt.subplots()
ax2.set_title("Overlapping Comparisons for HRI")
filenames = [f'./Hourly_Range_Index/FCC/FCC_HR_{year}.csv',f'./Hourly_Range_Index/RES/RES_HR_{year}.csv', f'./Hourly_Range_Index/OTT/OTT_HR_{year}.csv']

for i in range(len(filenames)):
    df = pd.read_csv(filenames[i])
    print(f'nan values for {filenames[i][21:24]}\n {df.isna().sum()}')
    df = df.dropna(subset=['X','Y'])
    duplicate_rows = df[df.duplicated()]
    print("duplicate rows", len(duplicate_rows))
    
    YEAR = df['YEAR'].tolist()
    MONTH = df['MONTH'].tolist()
    DAY = df['DAY'].tolist()
    HOUR = df['HOUR'].tolist()
    x = df["X"].tolist()
    y = df["Y"].tolist()
    HRIndex = np.maximum(x,y)

    MEAN = np.mean(HRIndex)
    STD_DEV = np.std(HRIndex)
    MEDIAN = np.median(HRIndex)
    print("Mean of HRI:", MEAN)
    print("Median of HRI:", MEDIAN)
    print("Sample Standard Deviation:", STD_DEV, end='\n\n')

    datetimeVals = []
    for j in range(len(YEAR)):
        datetimeVals.append(datetime.datetime(year=YEAR[j], month=MONTH[j], day=DAY[j], hour=HOUR[j]))
    
    ax1[i].bar(datetimeVals, HRIndex); ax1[i].set_title(f"Plot of {filenames[i].split("/")[-1][:-4]}")
    ax1[i].xaxis.set_major_locator(mdates.MonthLocator(interval=1))
    ax1[i].xaxis.set_major_formatter(mdates.DateFormatter('%b'))
    ax1[i].yaxis.set_minor_locator(tck.AutoMinorLocator())
    ax1[i].set_xlabel("Months")
    ax1[i].set_ylabel("Hourly Range Index (nT)")


    ax2.bar(datetimeVals, HRIndex, color=colours[i], label=filenames[i].split("/")[-1][:-4])
    ax2.xaxis.set_major_locator(mdates.MonthLocator(interval=1))
    ax2.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
    ax2.set_xlabel("Months") 
    ax2.set_ylabel("Hourly Range Index (nT)")
    ax2.legend()



plt.tight_layout()
plt.show()