# This is the template for AMATH 301 Written HW7, Spring 2026
import numpy as np
import pandas as pd
import scipy.optimize
import scipy.interpolate
import matplotlib.pyplot as plt
############################## CODING PROBLEMS ##############################
# Copy and paste anything you need from the coding problems here. 
""" !!!!!
 There are several writing problems so I setup the code for
     plotting for you. This template will only run when you
     have defined the appropriate An variables from the
     coding homework! Most of the writeup will be you
     attaching the plots and discussing the results.
"""

# This is the template for AMATH 301 Coding HW7, Spring 2026

############################## CODING PROBLEMS ##############################

import numpy as np
import pandas as pd
import scipy.optimize
import scipy.interpolate
import matplotlib.pyplot as plt

## ----- Problem 1 ----- ##
## Load and clean the data 
h_data = pd.read_csv("horizons_data.csv") 
h_data['delta'] = pd.to_numeric(h_data['delta'], errors='coerce')
# remove NaNs and strings at end of file 
h_data = h_data.dropna()
delta = h_data['delta'].to_numpy()

## Part b
# Save the index corresponding to date 2015-Apr-2024 00:00
# The code below does this for you
one_row_df = h_data[h_data[h_data.columns[0]] == "2015-Apr-24 00:00"]
date = one_row_df.index[0]

# Calculate the derivative, save it to A0!
A0 = (delta[date] - delta[date-1]) / 1 

## Part c - second order centered difference
""" for loop """
A1 = np.zeros(len(delta) - 2)
for i in range(1, len(delta) - 1):
    A1[i-1] = (delta[i+1] - delta[i-1]) / 2  

""" slicing """
A1 = (delta[2:] - delta[:-2]) / 2

    
    

## Part d - new forward difference formula
A2 = (-3*delta[0] + 4*delta[1] - delta[2]) / 2
## Part e - new backward difference formula
A3 = (3*delta[-1] - 4*delta[-1 -1] + delta[-1 - 2]) / 2
## The following code puts part c, d, and e together to
#    create one array for the derivative. You will use it in the
#    written homework. You do not need it here, but it may be helpful to look at!
deriv = np.concatenate(([A2], A1, [A3]))


## ----- Problem 2 ----- ##
df = pd.read_csv('seattle_tides.csv')

## Part a
tides = df['Pred'].to_numpy()
A4 = tides

## Part b -- done for you!
# Parse date and time into a single datetime column
df['datetime'] = pd.to_datetime(df['Date'] + ' ' + df['Time'])

# Choose a reference point — first row
reference = df['datetime'].loc[0]  

# Convert to hours since reference
df['Hours'] = (df['datetime'] - reference).dt.total_seconds() / 3600

## Part c - extract "Hours" column
A5 = df['Hours'].to_numpy()

"""
fig, ax = plt.subplots()
ax.plot(A5, A4, linestyle = 'none', marker = 'o')
plt.show()
"""
## Part d - use np.interp

target = pd.to_datetime('6/21/2026 12:42')
june21 = (target - reference).total_seconds() / 3600
A6 = np.interp(june21, A5, A4)

## Part e - use scipy.interpolate.CubicSpline

# Create the spline
spline = scipy.interpolate.CubicSpline(A5, A4)
# Evaluate the spline
target_2 = pd.to_datetime('6/21/2026 13:00')
june21_2 = (target_2 - reference).total_seconds() / 3600
A7 = spline(june21_2)

## Part f - find optimal time to arrive at tide pool
low = 1
July4 = df[df['Date']=="7/4/2026"]
july4_start = July4['Hours'].iloc[0]
lt = lambda t: spline(t) - low
A8 = scipy.optimize.fsolve(lt, july4_start + 8)

# check! Uncomment if you want to
"""
hours = July4['Hours'].to_numpy()
t_span = np.linspace(hours[0], hours[-1], 1000)
fig, ax = plt.subplots()
ax.plot(July4['Hours'], July4['Pred'], linestyle = 'none', marker = 'o')
ax.plot(t_span, spline(t_span))
plt.show()

result_time = reference + pd.Timedelta(hours=float(A8))
print(result_time.strftime('%H:%M')) # 12:30 makes sense!
"""

## Part g - polyfit
A9 = np.polyfit(A5, A4, 1)


## ----- Problem 3 ----- ##
df = pd.read_csv("salmon_data.csv")
df['Chinook'] = pd.to_numeric(df['Chinook'], errors='coerce')
# remove NaNs and strings at end of file 
df = df.dropna()
df = df[df['Year']<=2024]
year = df['Year'].to_numpy()
salmon = df['Chinook'].to_numpy()

## Part a
A10 = salmon
## Part b
spline2 = scipy.interpolate.CubicSpline(year, salmon)
ref = 2020.75
A11 = spline2(ref) 
## Part c
A12 = np.polyfit(year, salmon, 1)
## Part d
A13 = np.polyfit(year, salmon, 5)
## Part e
exact =  632461# The exact number of salmon in 2025
"""
#plot
fig, ax = plt.subplots()
t_span = np.linspace(year[0], year[-1], 1000)
ax.plot(year, salmon, linestyle = 'none', marker = 'o')
ax.plot(t_span, spline2(t_span), label = 'cubic fit')
ax.plot(t_span, np.polyval(A12, t_span), label = 'linear fit')
ax.plot(t_span, np.polyval(A13, t_span), label = '5th order fit')
ax.legend()
plt.show()
"""
#first method
pred1 = spline2(2025)
pred2 = np.polyval(A12, 2025)
pred3 = np.polyval(A13, 2025)

err1 = np.abs(pred1 - exact) / exact
err2 = np.abs(pred2 - exact) / exact
err3 = np.abs(pred3 - exact) / exact

A14 = np.array([err1, err2, err3])

## Part f
pred4 = spline2(2030)
pred5 = np.polyval(A12, 2030)
pred6 = np.polyval(A13, 2030)
A15 = np.array([pred4, pred5, pred6])

#############################################################################

## ----- Problem 1 ---- ##
# Make sure A1, A2, and A3 are defined
deriv = np.concatenate(([A2], A1, [A3]))

fig1, ax1 = plt.subplots(2, sharex=True)

# Define "days_from_origin" as Days after January 1, 2020
days_from_origin = np.linspace(0, delta.size, delta.size)
ax1[0].plot(days_from_origin, delta)
ax1[1].plot(days_from_origin, deriv)
# You create labels and any extra decorations you want.
ax1[0].set_ylabel('Delta (AU)')
ax1[1].set_ylabel('Deriv (AU/day)')
ax1[1].set_xlabel('Days since Origin')
fig1.suptitle('Delta and its Derivative Approximation')
plt.savefig('Derivative Approximations')


## ----- Problem 2 ----- ##
fig2, ax2 = plt.subplots()
hours = A5 # From coding solution
tides = A4 # From coding solution
t_span = np.linspace(hours[0], hours[-1], 1000)
ax2.plot(hours, tides, marker='.', linestyle='None')
# Plot the cubic splines interpolant below
ax2.plot(t_span, spline(t_span), label='Cubic Splines Interpolant')

# Plot the line of best fit
ax2.plot(t_span, np.polyval(A9, t_span), label='Line of best fit')
ax2.set_xlabel('Hours')
ax2.set_ylabel('Sea Level (ft)')
ax2.legend()
plt.savefig('Hours vs Sea Level')

## ----- Problem 3 ----- ##
fig3, ax3 = plt.subplots(3, sharex=True, sharey=True)

# This loop plots the Chinook data on each axis,
#   since it's needed on each axis.
# It assumes you have saved "year" from the DataFrame
for a in ax3:
    a.plot(year, A10, marker='.', label='Chinook Data')

# Plot the cubic spline below
# Assume cubic spline is implemented in "spline" function
# Assume hours is in salmon_hours for this problem.
salmon_hours = year
fine_hours = np.linspace(salmon_hours[0], salmon_hours[-1], 10000)
ax3[0].plot(salmon_hours, spline2(salmon_hours), label='Cubic Spline')

# Plot the degree-1 fit
# Assume the degree-1 fit is called "p1_salmon"
ax3[1].plot(fine_hours, np.polyval(A12, fine_hours), label='Degree-1 fit')

# Plot the degree-5 fit
# Assume the degree-5 fit is called p5_salmon
ax3[2].plot(fine_hours, np.polyval(A13, fine_hours), label='Degree-5 fit')

ax3[0].legend()
ax3[1].legend()
ax3[2].legend()
plt.savefig('Salmon Fits')
## Part b - lowest error... remember this is saved in A14!
print(A14)

## Part c - 2030 estimates... remember this is saved in A15!
print(A15)