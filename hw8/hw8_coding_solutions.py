# This is the template for AMATH 301 Coding HW8, Spring 2026

############################## CODING PROBLEMS ##############################

import numpy as np
import pandas as pd
import scipy.optimize
import matplotlib.pyplot as plt

#### ----- Problem 1 ----- ####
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

#plotting our model
"""
y = lambda t: y_model(a_opt, b_opt, r_opt, t)
fig, ax = plt.subplots()
t_span = np.linspace(A0[0], A0[-1], 100)
ax.plot(A0, A1, label = 'base data', linestyle = 'none', marker = 'o')
ax.plot(t_span, y(t_span), label = 'model fit', linestyle = 'none', marker = 'o')
ax.legend()
plt.show()
"""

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

#### ----- Problem 2 ----- ####

## Part a: Newton's method
# Define the root-finding problem, x'(t) = 0.
tol = 1e-9

f  = lambda t: (11/6) * (-1/12 * np.exp(-t/12) + np.exp(-t))    # x'(t)
fp = lambda t: (11/6) * (1/144 * np.exp(-t/12) - np.exp(-t))     # x''(t)

def newton(f, fp, x0, tol, max_iter):
    converged = False
    for i in range(max_iter):
        if np.abs(f(x0)) < tol:
            converged  = True
            root = x0
            return root, i + 1, converged
        else:
            x0 = x0 - f(x0) / fp(x0)
        if i == max_iter:
            print(f"Root not found in {i} iterations")

tmax = newton(f, fp, 4, tol, 1000)
A6 = tmax[0]
A7 = tmax[1]


## Part b: Gradient Descent

t0 = 4
t = t0
h = 0.1
tol = 1e-7

for i in range(10000):
    t = t + h*f(t)

    if np.abs(f(t)) < tol:
        t_max = t
        iter = i
        break

A8 = t_max
A9 = i




#### ----- Problem 3 ----- ####
f = lambda x: x**4 - 4*x**2 + x
fp = lambda x: 4*(x**3) - 8*x + 1
## Part a: Gradient descent
x0 = 2
x = x0
h = 0.01
tol = 1e-6

for i in range(10000):
    x = x - h*fp(x)

    if np.abs(fp(x)) < tol:
        x_min = x
        iter = i
        break

A10 = x_min
    

## Part b: Gradient descent with momentum
x = x0
beta = 0.95
v0 = 0
v = v0

for i in range(10000):
    v = beta*v - h*fp(x)
    x = x + v

    if np.abs(fp(x)) < tol:
        x_min = x
        iter = i
        break

A11 = x_min


#### ----- Problem 4 ----- ####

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



