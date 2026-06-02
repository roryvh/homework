# This is a template that you can and should use for your Homework 8 solutions
# for AMATH 301. Some parts are completed for you and you will need to fill in
# others. 

############################## WRITE-UP PROBLEMS ##############################

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import colormaps
import pandas as pd
import scipy.optimize

### ----- Problem 1 ----- ###
## Code for coding portion here
## Part a: load the data
data = pd.read_csv('CO2_Data.csv')
A0 = data['years after 1958'].to_numpy()
A1 = data['CO2 average'].to_numpy()
## Part b: Create SSE function
y_model = lambda a, b, r, t: a + b*np.exp(r*t)
def SSE(a, b, r):
    error = 0
    for i in range(len(A0)):
        error += (y_model(a, b, r, A0[i]) - A1[i])**2

    return error

A2 = SSE(280, 40, 0.15)
## Part c: Find optimal parameters
SSE_adapter = lambda p: SSE(p[0], p[1], p[2])

# We need to use "Nelder Mead"
optimal = scipy.optimize.minimize(SSE_adapter, [280, 40, 0.15], method = 'Nelder-Mead')
a_opt = optimal.x[0]
b_opt = optimal.x[1]
r_opt = optimal.x[2]
A3 = np.array([a_opt, b_opt, r_opt])



## Part d: New SSE function
y_model2 = lambda a, b, r, c, d, e, t: a + b*np.exp(r*t) + c*np.sin(d*(t-e))

def SSE_2(a, b, r, c, d, e):
    error = 0
    for i in range(len(A0)):
        error += (y_model2(a, b, r, c, d, e, A0[i]) - A1[i])**2

    return error

A4 = SSE_2(280, 40, 0.15, 5, 6, 0)

## Part e: Find optimal parameters. Make sure to use new SSE function!
SSE_adapter2 = lambda p: SSE_2(p[0], p[1], p[2], p[3], p[4], p[5])
optimal2 = scipy.optimize.minimize(SSE_adapter2, [A3[0], A3[1], A3[2], 5, 6, 0],  method = 'Nelder-Mead', options={'maxiter':2000})
a2_opt = optimal2.x[0]
b2_opt = optimal2.x[1]
r2_opt = optimal2.x[2]
c2_opt = optimal2.x[3]
d2_opt = optimal2.x[4]
e2_opt = optimal2.x[5]

A5 = np.array([a2_opt, b2_opt, r_opt, c2_opt, d2_opt, e2_opt])
## Plot using these specifications
# You may need to change this to match your variable names.
# You may also need to edit it to include legends, etc. 
y = lambda t: y_model(a_opt, b_opt, r_opt, t)
y2 = lambda t: y_model2(a2_opt, b2_opt, r2_opt, c2_opt, d2_opt, e2_opt, t)
fig, ax = plt.subplots(2)
t_span = np.linspace(A0[0], A0[-1], 1000)
ax[0].plot(A0, A1, label = 'base data', color = 'k', linestyle = 'none', marker = '.')
ax[0].plot(t_span, y(t_span), color = 'r', label = 'model 1 fit', linestyle = 'none', marker = '.')
ax[1].plot(A0, A1, label = 'base data', color = 'k', linestyle = 'none', marker = '.')
ax[1].plot(t_span, y2(t_span), color = 'r', label = 'model 2 fit', linestyle = 'none', marker = '.')

fig.supxlabel('Years since January 1958')
fig.supylabel('Atmospheric CO2')
fig.suptitle('Atmospheric CO2 vs Year')
ax[0].legend()
ax[1].legend()
plt.savefig('Atmospheric CO2 vs Year')
# ^ HW said no lines, but you can use lines to see the data
# It will be covered up anyway by the fits.


### ----- Problem 2 ----- ###
## Code for coding portion here
f = lambda x: x**4 - 4*x**2 + x
fp = lambda x: 4*(x**3) - 8*x + 1
fig2, ax2 = plt.subplots(2, figsize = (10,8))
fig2.supxlabel("Number of iterations")
fig2.suptitle("Gradient descent with and without momentum")
xplot = np.linspace(-3,3,1000)
ax2[0].plot(xplot, f(xplot), color='k')
ax2[1].plot(xplot, f(xplot), color='k')

# Gradient descent for loop, coding problem 3a
x0 = 2
h = 0.01
tol = 1e-6
""" for loop below """
x = x0
for k in range(len(xplot)):
    # gradient descent
    x = x - h*fp(x)
    ax2[0].plot(x, f(x), marker='o', color='r',
                linestyle='None')
    if np.abs(fp(x)) < tol:
        x_min = x
        iter = k
        break
                
# Plot minimum as blue dot
ax2[0].plot(x_min, f(x_min), label = 'gd w/o momentum guess', color = 'red', linestyle = 'none', marker = 'o')
ax2[0].plot(x_min, f(x_min), label = 'minimum', color = 'blue', linestyle = 'none', marker = 'o')    

ax2[0].set_ylabel("GD iterations")

# Gradient descent with momentum, coding problem 3b
x0 = 2
h = 0.01
tol = 1e-6
v0 = 0
v = v0
beta = 0.95
x = x0
""" for loop below"""
x = x0
for k in range(len(xplot)):
    v = beta*v - h*fp(x)
    x = x + v
    # gradient descent with momentum
    ax2[1].plot(x, f(x), marker='o', color='r',
                linestyle='None')
    if np.abs(fp(x)) < tol:
        x_min = x
        iter = k
        break
 
# Plot minimum as blue dot
ax2[1].plot(x_min, f(x_min), label = 'gd w/ momentum guess', color = 'red', linestyle = 'none', marker = 'o')
ax2[1].plot(x_min, f(x_min), label = 'minimum', color = 'blue', linestyle = 'none', marker = 'o')
    

ax2[1].set_ylabel("GD with momentum iterations")

ax2[0].legend()
ax2[1].legend()
plt.savefig('Comparing GD with and without Momentum')
### ----- Problem 3 ----- ###
## Code for coding portion here
## Part a: Anonymous function for f
f = lambda x, y: (x**2 + y - 11)**2 + (x + y**2 - 7)**2
f_anon = lambda p: f(p[0], p[1])

A12 = f_anon([3, 4])
## Part b: Anonymous function for gradient
fpx = lambda x, y: 4*(x**3) - 42*x + 4*x*y + 2*(y**2) - 14
fpy = lambda x, y: 4*(y**3) - 26*y + 4*x*y + 2*(x**2) - 22

grad_adapter = lambda p: np.array([fpx(p[0], p[1]), fpy(p[0], p[1])])
A13 = grad_adapter([3, 4])
A14 = np.linalg.norm(A13)
## Part c: Gradient descent
h = 0.01
p0 = np.array([-4, 0])
p = p0
tol = 1e-8
for i in range(10000):
    p = p - h*grad_adapter(p)

    if np.linalg.norm(grad_adapter(p)) < tol:
        p_min = p
        iter = i
        break

A15 = p_min
A16 = iter


## CODE END ##


fig_cont, ax_cont = plt.subplots()
x = np.linspace(-7, 7, 1000)
y = np.linspace(-7, 7, 1000)

x_mesh, y_mesh = np.meshgrid(x, y)
cont = ax_cont.contour(x_mesh, y_mesh, f(x_mesh, y_mesh), np.logspace(-1, 3, 22), cmap = 'Spectral')

#colorbar
plt.colorbar(cont)

#argmin
ax_cont.plot(p[0], p[1], linestyle = 'none', color = 'red', marker = 's', markersize = '3')

#axes
fig_cont.supxlabel('x')
fig_cont.supylabel('y')
fig_cont.suptitle("Himmelbau's Function Contour Map" )
plt.savefig("Contour Map")
