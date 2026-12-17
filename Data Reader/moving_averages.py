import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.stattools import adfuller
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
import warnings
import itertools

warnings.filterwarnings('ignore')
data = pd.read_csv('./Hourly_Range_Index/Combined_FCC.csv')
data["Datetime"] = pd.to_datetime(data["Datetime"])
data['HR'] = pd.to_numeric(data['HR'], errors='coerce')
ts = data['HR']

# '''
# Step 1
# record about how this series is stationary, 
# ADF Statistic: -11.251883
# p-value: 0.000000
# record this and figure out what it means (no differencing needed)
# '''
# ts = ts.dropna()
# result = adfuller(ts)
# print('ADF Statistic: %f' % result[0])
# print('p-value: %f' % result[1])

# if result[1] > 0.05:
#     print("Series is non stationary; differencing is needed.")
# else:
#     print("Series is stationary; no differencing needed.")


ts_diff = ts.diff().dropna()

plot_acf(ts_diff)
plt.show()

# best_aic = np.inf
# best_order = None
# best_model = None


# model = ARIMA(ts, order=(3, 0, 3))
# results = model.fit()

# model_fitted = model.fit()

# fitted_values = model_fitted.fittedvalues

# plt.figure()
# plt.plot(ts, label='Actual HR Data', color='blue', alpha=0.6)
# plt.plot(fitted_values, label='ARMA Model Fitted Values', color='red', linestyle='--')

# plt.title(f'ARMA({3}, 0, {3}) Model Fit vs Actual Data')
# plt.xlabel('Time/Index')
# plt.ylabel('HR Values')
# plt.legend()
# plt.show()

'''import pandas as pd
import matplotlib.pyplot as plt
fig1, ax1 = plt.subplots()
fig2, ax2 = plt.subplots()

df = pd.read_csv(f'/home/andyluo/Code/Data Processing/Solar_Wind_Data/SolarWind_FORMAT1_COMBINED.csv')
df2 = pd.read_csv(f'/home/andyluo/Code/Data Processing/Solar_Wind_Data/SolarWind_FORMAT1_COMBINED.csv')
df["Datetime"] = pd.to_datetime(df["Datetime"])
df2["Datetime"] = pd.to_datetime(df2["Datetime"])
df = df.set_index("Datetime")
df["xBzSMA"] = df['B_GSM_Z'].rolling(window="730D", min_periods=40500).mean()
# df["xHRSMA2"] = df['HR'].rolling(window=int(720*1), min_periods=1).mean()

ax1.plot(df['xBzSMA'])
ax1.set_xlabel("Years") 
ax1.axhline(y=0, color='black', linestyle='--')
ax1.set_ylabel("Magnetic Field (nT)")
ax1.set_title("Moving Averages Plot of Solar Wind Bz")
ax2.plot(df2["Datetime"],df2["B_GSM_Z"])
plt.show()'''

