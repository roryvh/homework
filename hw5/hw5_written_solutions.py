# AMATH 301, Spring 2026, HW5 Written Template
############################## WRITTEN PROBLEMS ##############################

# We always start with importing the modules we will need for this assignment.
# You should only use the following modules on this assignment: numpy, matplotlib, and scipy
# Trying to import others may lead to attempts marked as INCORRECT on Gradescope.

import numpy as np
import scipy.integrate # new imports!
import scipy.optimize  # new imports!
import matplotlib.pyplot as plt


## ----- Problem 1 ----- ##
# Coding work may need to be used here, input it yourself.
## ----- Problem 1 ----- ##
mu = 85; sigma = 8.3
kitty = lambda x: np.exp(-(x-mu)**2/(2*sigma**2))/np.sqrt(2*np.pi*sigma**2)


## Part a
a = 110
b = 130
A0 = scipy.integrate.quad(kitty, a, b)[0]

## Part b, c, d
dx = np.array([2**-1, 2**-2, 2**-3, 2**-4, 2**-5, 2**-6, 2**-7, 2**-8, 2**-9, 2**-10, 2**-11, 2**-12])
A1 = np.zeros(len(dx))
A2 = np.zeros(len(dx))
A3 = np.zeros(len(dx))
for i in range(len(dx)):
    x = np.arange(a, b + dx[i]/2, dx[i])
    A1[i] = np.sum(dx[i]*kitty(x[0:-1]))
    A2[i] = np.sum(dx[i]*kitty(x[1:]))
    A3[i] = (A1[i] + A2[i]) / 2


#Part E
A4 = np.zeros(len(dx))
for i in range(len(dx)):
    x = np.arange(a, b + dx[i]/2, dx[i])
    A4[i] = (dx[i] / 3) * (kitty(x[0]) + (4 * (np.sum(kitty(x[1:-1:2])))) + (2 * np.sum(kitty(x[2:-1:2]))) + kitty(x[-1])) 
A5 = np.abs(A1-A0)
A6 = np.abs(A3-A0)
A7 = np.abs(A4-A0)
"""
Parts b - g can be done all together with one loop.
    Try it if you are feeling confident.
    If not, try it one loop at a time and see if you can combine it later.
"""

## Part h
for i in range(len(dx)):
    if A6[i] < 1e-10:
        A8 = i + 1
        break
    

# Create figure
fig, ax = plt.subplots()
# Plot your errors below
dx_vals = 2**(-np.arange(1, 12+1/2, 1))
# ax.loglog(....) # Create log log plot.
ax.loglog(dx_vals, A5, label = 'forward difference', color = 'r', marker = 'o', linestyle = 'none')
ax.loglog(dx_vals, A6, label = 'trapezoidal', color = 'orange', marker = 'd', linestyle = 'none')
ax.loglog(dx_vals, A7, label = "simpson's", color = 'green', marker = 's', linestyle = 'none')
# Trendlines
# To create a straight line, use plot y = x, or dx_vals vs. dx_vals
# The plot below creates a faint (alpha = 0.6) dashed line (linestyle = '--')
ax.loglog(dx_vals, (A5[-1]/dx_vals[-1])*dx_vals, color = 'r', linestyle='--', alpha=0.6,
          label=r"$O(h)$") # O(h) trendline
ax.loglog(dx_vals, (A6[4]/dx_vals[4]**2)*(dx_vals**2), color = 'orange', linestyle = '--', alpha = 0.6,
          label=r"$O(h^2)$") #O(h^2) trendline
ax.loglog(dx_vals, (A7[6]/dx_vals[6]**4)*(dx_vals**4), color = 'g', linestyle = '--', alpha = 0.6,
          label=r"$O(h^4)$") #O(h^3) trendline
# I'll let you think about how to create a line with slope 2, 3, or 4.
# You should also change the y-intercept to make the trendlines match your data.
#   Hint: remember log rules! log(a*x^n) = log(a) + n*log(x)

# Create a horizontal line using ax.axhline(...)
ax.axhline(y=1e-16, color='k')

ax.legend()
ax.set_xlabel(r'$\log(h)$')
ax.set_ylabel('Error')
ax.set_title('Convergence of numerical integration schemes')
plt.savefig('Convergence of numerical integration schemes')



## ----- Problem 2 ----- ##
# Coding work may need to be used here, input it yourself.


def forward_euler(ode, IC, t):
    """
    Inputs:
        - ode = lambda or python function, of the form ode(t,V)
                t is independent variable, V is dependent variable
        - IC = the initial condition
        - t  = times at which we want the solution. Extract dt from this.
    """
    V = np.zeros(t.size) # Setup solution array 
    V[0] = IC			 # Define the initial condition
    dt = t[1]-t[0]		 # Calculate dt
    
    # Use a for loop for Forward Euler
    for i in range(t.size - 1):
        V[i+1] = V[i] + dt * ode(t[i], V[i])
    
    return V

# Setup the ODE, including the required parameters
R = 1e-5
C = 1
V0 = 0 					# Define the initial condition
T = 1e-3				# Define the final time

# Define V_source. Hint: use a def function!

def V_source(t):
    return np.where(t < 4e-4, 0, 5)
"""
t = np.linspace(0, T, 100)
fig, ax = plt.subplots()
ax.plot(t, V_source(t))
plt.show()
"""
dvdt = lambda t, V: (V_source(t) - V) / (R*C)

## Part a - check f(t,V)
A9 = dvdt(3, 3)
## Part b - Forward Euler with small dt
dt = 1e-7

# Create t_span from dt
t_span = np.arange(0, T+dt/2, dt)
A10 = forward_euler(dvdt, V0, t_span)

## Part c - Forward Euler with larger dt
dt = 2e-5
# Create a new t_span from this dt
t_span2 = np.arange(0, T+dt/2, dt)
A11 = forward_euler(dvdt, V0, t_span2)

"""
fig, ax = plt.subplots(1, 2)
ax[0].plot(t_span, A10)
ax[1].plot(t_span2, A11)

plt.show()
"""
## Part d - Backward Euler
# Same dt and t_span as above
A12 = np.zeros(len(t_span2))
A12[0] = V0

for i in range(len(t_span2) - 1):
    f = lambda V_next: V_next - A12[i] - dt*dvdt(t_span2[i+1], V_next)
    A12[i+1] = scipy.optimize.fsolve(f, A12[i])[0]


#graphs
fig2, ax2 = plt.subplots(3, 1)
ax2[0].plot(t_span, A10, label = 'forward euler - dt = 1e-7')
ax2[1].plot(t_span2, A11, label = 'forward euler - dt = 2e-5')
ax2[2].plot(t_span2, A12, label = 'backward euler - dt = 2e-5')

#figure edits
plt.suptitle('Convergence of Euler Methods for varying dt sizes')
ax2[0].legend()
ax2[1].legend()
ax2[2].legend()
plt.savefig('Convergence of Euler Methods for varying dt sizes')
