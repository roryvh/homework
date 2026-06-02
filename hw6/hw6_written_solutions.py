# This is the template for AMATH 301 Written HW6, Spring 2026

############################## WRITTEN PROBLEMS ##############################
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy.integrate
import matplotlib.dates as dates

### Include all the coding portions of the homework that you need here.

## ----- Problem 1 ----- ##
# Look at past homework solutions to see how this ODE is setup, or practice it now!
# Setup the ODE, including the required parameters
R = 1e-5
C = 1
V0 = 0 					# Define the initial condition
T = 1e-3				# Define the final time

def V_source(t):
    return np.where(t < 4e-4, 0, 5)
"""

"""
dvdt = lambda t, V: (V_source(t) - V) / (R*C)

sol = scipy.integrate.solve_ivp(dvdt, [0, 1e-3], [0])

A0 = sol.y[0]
A1 = sol.t


## ----- Problem 2 ----- ##
b = 0.05; g = 9.81; L = 10; omega = 2/3; T = 200; A = 0

# Setup the equations
dthdt = lambda theta, v, t: v
dvdt = lambda theta, v, t: -b*v - (g/L)*np.sin(theta) + A*np.cos(omega*t)  
# Setup the system of equations
ode_system = lambda theta, v, t: np.array([dthdt(theta, v, t), dvdt(theta, v, t)])

# Create a function that will work for solve_ivp
ode = lambda t, p: ode_system(p[0], p[1], t)

A2 = ode(1, [2,3])

# Solve the IVP

sol1 = scipy.integrate.solve_ivp(ode, [0, T], [0, 1], t_eval = np.linspace(0, T, 1000))
A3 = sol1.y[0]
A4 = sol1.y[1]

# New A Value
A = 0.37

ode2 = lambda t, p: ode_system(p[0], p[1], t)
A5 = ode2(1, [2, 3])

sol2 = scipy.integrate.solve_ivp(ode2, [0, T], [0, 1], t_eval = np.linspace(0, T, 1000))
A6 = sol2.y[0]
A7 = sol2.y[1]



## ----- Problem 3 ----- ##
h_data = pd.read_csv("horizons_data.csv")

## Part a - save the size
A8 = h_data.size
## Part b - clean the data
# Select the delta data, convert strings (at end of file) to NaNs
h_data['delta'] = pd.to_numeric(h_data['delta'], errors='coerce')
# remove NaNs and strings at end of file 
h_data = h_data.dropna()
# Save size
A9 = h_data.size
## Part c
target_date = "2015-Apr-24 00:00"
# hint! Use h_data.columns and then index that.
# Try to avoid hardcoding the column name!
index = h_data[h_data[h_data.columns[0]] == target_date]
A10 = index.index[0]
## Part d
A11 = h_data['delta'].to_numpy()

## Part e
A12 = np.mean(A11)

## Part f
A13 = np.min(A11)

## Part g
close = h_data.index[np.argmin(A11)]
A14 = h_data.loc[close, h_data.columns[0]]
## Part h
mars = A11[A11 < 0.5]
A15 = mars.size

## ----- Problem 1 ----- ##

fig, ax  = plt.subplots()
ax.plot(np.linspace(0, T, 1000), A3, label = 'A = 0')
ax.plot(np.linspace(0, T, 1000), A6, label = 'A = 0.37')

ax.set_xlabel('t (s)')
ax.set_ylabel(rf'$\theta$ (rad)')
fig.suptitle('Damped Pendulum Oscilation')
ax.grid()
ax.legend()
plt.savefig('Damped Pendulum Oscilation')

## ----- Problem 2 ----- ##

## Part a - line plot... you should be able to do that one!
#date framing
recent_date = "2000-Jan-01 00:00"
target_index = h_data[h_data[h_data.columns[0]] == recent_date].index[0] 
recent = h_data[h_data.index >= target_index]
recent_delta = recent['delta'].to_numpy()

#days after Jan 1, 2020
origin = pd.to_datetime("2000-Jan-01 00:00", format='%Y-%b-%d %H:%M')
recent_time = pd.to_datetime(recent[recent.columns[0]], format='%Y-%b-%d %H:%M')
recent_days = ((recent_time - origin).dt.total_seconds() / 86400).to_numpy()  # days
recent_time = recent_time.to_numpy()

# Find minimum location in terms of days
min_idx = np.argmin(recent_delta)
min_day = recent_days[min_idx]
min_val = A13 

fig2, ax2 = plt.subplots()
ax2.plot(recent_time, recent_delta, ms = 1, label = 'Asteroid Distance', marker = 'o', linestyle = 'None')
ax2.axhline(A12, color='black', label=f'Mean ({A12:.3f} AU)')
ax2.plot(recent_time[min_idx], min_val, 'ro', label=f'Minimum ({min_val:.3f} AU)')
ax2.set_xlabel('Date')
ax2.set_ylabel('Distance from Earth (AU)')
ax2.xaxis.set_major_locator(dates.MonthLocator(interval=24))
ax2.xaxis.set_major_formatter(dates.DateFormatter('%Y-%b'))
fig2.suptitle('Asteroid Distances from Earth')
ax2.legend()
ax2.grid()
plt.gcf().autofmt_xdate()
plt.tight_layout()
plt.savefig('Asteroid Distances')

## Part b - histogram example
fig, ax = plt.subplots()
# Assume x is some array
x = h_data['delta'].to_numpy() # An example, you won't use this in your solutions
ax.hist(x, bins=100, color='cyan', edgecolor='black', label='Histogram of data, x')
plt.axvline(A12, color = 'k', linestyle = 'dashed', label = 'Mean')
# You will want to use delta, not x!
# Try playing around with 'bins' and 'color' until you get a plot you like
ax.set_xlabel('Distance from Earth (AU)')
ax.set_ylabel('Frequency')
fig.suptitle('Delta Histogram since Jan 1, 2000')
ax.legend()
plt.savefig('Delta Histogram')