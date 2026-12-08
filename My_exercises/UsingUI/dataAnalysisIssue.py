# Import needed modules.
import pandas as pd
import numpy as np
import scipy as sp
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import seaborn as sns

# Identify our local data file for import. Use the upload button in left menu then copy and paste the file path here.
file = "/Users/pmackenz/Desktop/combined.csv-unpaired-points-xyz.csv"

#open file
try:
    fi = open(file,'r')
except:
    raise IOError(f"Cannot open {file} for reading")

# Store the contents in a pandas dataframe.
df1 = pd.read_csv(file, usecols=[0,1,2])
df2 = pd.read_csv(file, usecols = [3,4,5])


# Uncomment below to check the first few rows of each dataframe.
print (df1.head(3))
print (df2.head(3))

# Create a time series to add to the dataframe.

# equal to one over the framerate.
step = 1/120
# add a time step up to and including the last index.
last = df1.index[-1] + 1
#create a range of numbers that goes from 0 to the last time frame by the steps of the frame rate
time = np.arange(0, last, step)
#make that range into a dataframe
time = pd.DataFrame(time)
# Add the timeseries as a column named 'time' to the dataframe.
df1['time'] = time
df2['time'] = time

print (df1.head())
print (df2.head())

# Create a dataframe for the first ball drop change the header based on track of interest, z_n
d1 = df1[['time','z_1']]
print(d1.head(3))

d2 = df2[['time','z_2']]
print (d2.head(3))

# Drop NaN rows and reset the index.
drop1 = d1.dropna(subset=["z_1"], axis=0, inplace=False)
drop1.reset_index(drop=True, inplace=True)
print(drop1.head())

drop2 = d2.dropna(subset=["z_2"], axis=0, inplace=False)
drop2.reset_index(drop=True, inplace=True)
print(drop2.head())

# Add a position change, time change, and velocity column.
df01 = drop1[['z_1','time']].diff()
drop1.insert(2, 'delta_z', df01['z_1'])
drop1.insert(3, 'delta_t', df01['time'])
drop1.insert(4, 'velocity', drop1['delta_z']/drop1['delta_t'])

drop2.insert(2, 'delta_z', drop2['z_2'].diff())
drop2.insert(3, 'delta_t', drop2['time'].diff())
drop2.insert(4, 'velocity', drop2['delta_z']/drop2['delta_t'])

# Drop the NaN values in the first row.
drop1 = drop1.dropna (subset = ["delta_z"], axis=0)
drop1.reset_index(drop=True, inplace=True)

drop2 = drop2.dropna (subset = ["delta_z"], axis=0)
drop2.reset_index(drop=True, inplace=True)

# Visually inspect first few rows.
print (drop1.head(3))
print (drop2.head(3))
