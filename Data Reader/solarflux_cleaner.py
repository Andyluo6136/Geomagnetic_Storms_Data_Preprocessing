import pandas as pd
import numpy as np
df = pd.read_csv('/home/andyluo/Code/Data Processing/Solar_Flux/Daily_Solar_Flux_1947-2025.csv')

df = df.replace(99999, np.nan)


df.to_csv('/home/andyluo/Code/Data Processing/Solar_Flux/Daily_Solar_Flux_1947-2025.csv', index=False)