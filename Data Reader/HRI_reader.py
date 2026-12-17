import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as tck
import numpy as np
import pandas as pd
import datetime

colours = ["darkorange", "green", "royalblue"]
fig1, ax1 = plt.subplots(3,1, layout='constrained')
fig2, ax2 = plt.subplots()
ax2.set_title("Overlapping Comparisons for HRI")
fig1.supylabel("Hourly Range Index (HR)")
fig1.supxlabel("Time")

fig1.set_facecolor("lightgrey")
fig2.set_facecolor("lightgrey")

for i in range(3):
    df = pd.DataFrame(columns=['Datetime','HR_X','HR_Y','HR'])
    for j in range(1998, 2025):
        filenames = [f'./Hourly_Range_Index/FCC/FCC_HR_{j}.csv',f'./Hourly_Range_Index/RES/RES_HR_{j}.csv', f'./Hourly_Range_Index/OTT/OTT_HR_{j}.csv']
        temp_df = pd.read_csv(filenames[i])
        print(f'nan values for {filenames[i][21:24]}\n {temp_df.isna().sum()}')
        
        datetimeVals = (pd.to_datetime(temp_df["Datetime"], format='%Y-%m-%d %H:%M:%S'))
        HR_X = temp_df["HR_X"]
        HR_Y = temp_df["HR_Y"]
        HRIndex = temp_df["HR"]

        print(HRIndex.shape)

        MEAN = np.mean(HRIndex)
        STD_DEV = np.std(HRIndex)
        MEDIAN = np.median(HRIndex)
        print("Mean of HRI:", MEAN)
        print("Median of HRI:", MEDIAN)
        print("Sample Standard Deviation:", STD_DEV, end='\n\n')

        df = pd.concat([df, temp_df], ignore_index=True)
        
        # for k in range(len(YEAR)):
        #     dt = datetime.datetime(year=YEAR[k], month=MONTH[k], day=DAY[k], hour=HOUR[k])
        #     datetimeVals.append(np.datetime64(dt))

        # dfw = pd.DataFrame({"Datetime":datetimeVals, "HR_X": df["X"], "HR_Y":df["Y"], "HR":HRIndex})
        # dfw.to_csv(filenames[i], index=False)
    print(df.columns)
    dfw = pd.DataFrame({"Datetime":df["Datetime"], "HR_X": df["HR_X"], "HR_Y":df["HR_Y"], "HR":df["HR"]})
    dfw.to_csv(f"./Hourly_Range_Index/Combined_{filenames[i].split("/")[-2]}.csv", index=False)

    # ax1[i].plot(df["Datetime"], df["HR"])
    # ax2.plot(df["Datetime"], df["HR"], color=colours[i], label=filenames[i].split("/")[-1][:-4])
    
    # ax1[i].set_title(f"Plot of {filenames[i].split("/")[-2]}")
    # ax1[i].xaxis.set_major_locator(mdates.MonthLocator(interval=1))
    # ax1[i].xaxis.set_major_formatter(mdates.DateFormatter('%b'))


    # ax2.xaxis.set_major_locator(mdates.MonthLocator(interval=1))
    # ax2.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
    # ax2.set_xlabel("Months") 
    # ax2.set_ylabel("Hourly Range Index (nT)")
    # ax2.legend()



plt.tight_layout()
plt.show()