import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as tck
import numpy as np
import pandas as pd
import datetime


colours = ["darkorange", "green", "royalblue"]
fig1, ax1 = plt.subplots(3,1, layout='constrained')
fig2, ax2 = plt.subplots()
ax2.set_title("Overlapping Comparisons for HR")
fig1.supylabel("Frequency")
fig1.supxlabel("Hourly Range Index (nT)")
fig1.suptitle("Histogram of HR Frequency")


fig1.set_facecolor("lightgrey")
fig2.set_facecolor("lightgrey")
filenames = [f'/home/andyluo/Code/Data Processing/Hourly_Range_Index/Combined_FCC.csv', f'/home/andyluo/Code/Data Processing/Hourly_Range_Index/Combined_RES.csv',f'/home/andyluo/Code/Data Processing/Hourly_Range_Index/Combined_OTT.csv']
# filenames = [f'/home/andyluo/Code/Data Processing/Hourly_Range_Index/FCC/FCC_HR_1999.csv',f'/home/andyluo/Code/Data Processing/Hourly_Range_Index/OTT/OTT_HR_1999.csv', f'/home/andyluo/Code/Data Processing/Hourly_Range_Index/RES/RES_HR_1999.csv']


for i in range(len(filenames)):
    df = pd.read_csv(filenames[i])
    df["Datetime"] = pd.to_datetime(df["Datetime"])
    ax2.hist(df["HR"], label=filenames[i].split("/")[-1][:-4], edgecolor="lightgrey")

    ax1[i].hist(df["HR"], label=filenames[i].split("/")[-1][:-4], edgecolor="lightgrey")

    # ax1[i].plot(df["Datetime"], df["HR"])
    ax1[i].set_title(f"Plot of {filenames[i].split("/")[-1][-7:-4]}")
    # ax1[i].xaxis.set_major_locator(mdates.YearLocator(3))

    # ax2.xaxis.set_major_locator(mdates.YearLocator(3))
    ax2.set_xlabel("Year") 
    ax2.set_ylabel("Hourly Range Index (nT)")
    ax1[i].set_yscale('log')
    ax2.legend()


plt.tight_layout()
plt.show()