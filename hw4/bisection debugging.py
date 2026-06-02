
############################## CODING PROBLEMS ##############################

# We always start with importing the modules we will need for this assignment.
# You should only use the following modules on this assignment: numpy, matplotlib, and pandas
# Trying to import others may lead to attempts marked as INCORRECT on Gradescope.

import numpy as np
import matplotlib.pyplot as plt

## ----- Problem 1 ----- ##

## Part a
f = lambda x: x**3 - (6 / 5) * x**2 - (9 / 5) * x + 1 / 2 # Create Lambda function here
A0 = f(2) # Check that it's defined correctly

#plotting f(x)
x = np.linspace(-3, 3, 1000)
y = f(x)
fig, ax = plt.subplots(figsize = (10, 8))
ax.plot(x, y, label=r'$x^3 - \frac{6}{5}x^2 - \frac{9}{5}x + \frac{1}{2}$')
ax.set_title(r'$x^3 - \frac{6}{5}x^2 - \frac{9}{5}x + \frac{1}{2}$')
ax.set_xlabel("x")
ax.set_ylabel(rf"f(x)")
ax.grid()
ax.legend()
plt.savefig('f(x) in [-10, 10]')

## bisection function from class
def bisection(f, a, b, tol, max_iter):
    for i in range(max_iter):
        # check signs of f(a) and f(b)
        if f(a)*f(b) > 0:
            print("a and b have the same sign, there is no root in this interval")
            break
        # calculate xstar, the midpoint of a and b
        else:
            xstar = (b + a) / 2
        # move endpoints based on the sign of f(xstar)
        if np.abs(f(xstar)) < tol:
            return xstar, i + 1
        elif f(xstar)*f(a) > 0:
            a = xstar
        else:
            b = xstar
        #check if we've reached max iterations
        if i == max_iter - 1:
            print(f"Root not found in {i} iterations")   

## Part b
            
A1 = bisection(f, -2, 3, 1e-8, 1000)[0]

## Part c

A2 = bisection(f, 0, 1, 1e-10, 1000)[0]
A3 = bisection(f, 0, 1, 1e-10, 1000)[1]


## Part d - Newton's
# I recommend creating a function for Newton's method!
def newton(f, fp, x0, tol, max_iter):
    converged = False
    for i in range(max_iter):
        if np.abs(f(x0)) < tol:
            converged  = True
            root = x0
            return root, i + 1, converged
        else:
            x0 = x0 - f(x0) / fp(x0)
        if i == max_iter -1:
            print(f"Root not found in {i} iterations")
                 
# An anonymous function is needed for f'(x)
fp = lambda x: 3*x**2 - (12 / 5) * x - (9 / 5) # Anonymous function for f'(x)
x0 = 1

A4 = newton(f, fp, 1, 1e-10, 1000)[0]
A5 = newton(f, fp, 1, 1e-10, 1000)[1]


## Part e
x0 = 1.27
A6 = newton(f, fp, x0, 1e-10, 1000)[0]


## Part f
x0 = 1.2717797887081348
A7 = newton(f, fp, x0, 1e-10, 1000)[0]
A8 = newton(f, fp, x0, 1e-10, 1000)[1]


## Part g - False position
def false_position(f, a, b, tol, max_iter):
    # check signs of a and b
    for i in range(max_iter):
        if f(a)*f(b) > 0:
            print("a and b have the same sign, there is no root in this interval")
            break
        # calculate xstar
        else:
            xstar = b - (f(b) * ((b - a) / (f(b) - f(a))))
        if np.abs(f(xstar)) < tol:
            return xstar, i + 1
        if i == max_iter - 1:
            print(f'Root not found in {i} iterations')

print(false_position(f, -2, 3, 1e-8, 1000))
#A9 = false_position(f, -2, 3, 1e-8, 1000)[0]
#A10 = false_position(f, -2, 3, 1e-8, 1000)[1]