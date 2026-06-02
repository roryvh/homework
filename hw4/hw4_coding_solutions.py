
############################## CODING PROBLEMS ##############################

# We always start with importing the modules we will need for this assignment.
# You should only use the following modules on this assignment: numpy, matplotlib, and pandas
# Trying to import others may lead to attempts marked as INCORRECT on Gradescope.

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

## ----- Problem 1 ----- ##

## Part a
f = lambda x: x**3 - (6 / 5) * x**2 - (9 / 5) * x + 1 / 2 # Create Lambda function here
A0 = f(2) # Check that it's defined correctly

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
        if i == max_iter:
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
        elif f(xstar)*f(a) > 0:
            a = xstar
        else:
            b = xstar
        if i == max_iter - 1:
            print(f'Root not found in {i} iterations')

A9 = false_position(f, -2, 3, 1e-8, 1000)[0]
A10 = false_position(f, -2, 3, 1e-8, 1000)[1]
            
#plotting f(x)
x = np.linspace(-2, 3, 1000)
y = f(x)
fig, ax = plt.subplots(figsize = (10, 8))
ax.plot(x, y, label= 'f(x)')
ax.set_ylim(-2, 2)
plt.axhline(y = 0, color = 'k')
ax.set_xlabel("x")
ax.set_ylabel(rf"f(x)")
fig.suptitle(r'Root finding for $x^3 - \frac{6}{5}x^2 - \frac{9}{5}x + \frac{1}{2}$')
#markers
ax.plot(A4, f(A4), marker = 'o', color = 'red', linestyle = 'None', label = f'{A4:.4f}, {f(A4)}')
ax.plot(A6, f(A6), marker = 'o', color = 'red', linestyle = 'None', label = f'{A6:.4f}, {f(A6)}')
ax.plot(A7, f(A7), marker = 'o', color = 'red', linestyle = 'None', label = f'{A7:.4f}, {f(A7):.4f}')

ax.grid()
ax.legend()
plt.savefig('f(x) in [-2, 3]')

## ----- Problem 2 ----- ##
from scipy.special import ellipe
def ellipse_perimeter(a, b):
    
    """Calculate the perimeter of an ellipse with semi-major axis a and semi-minor axis b. Uses the complete elliptic integral of the second kind.
    The perimeter is given by 4*a*E(e^2), where e is the eccentricity of the ellipse. """

    # Eccentricity of the ellipse 
    e = np.sqrt(1 - (b/a)**2)
    return 4 * a * ellipe(e**2)

## Part a
# We will use a=5 for these problems. Define a lambda function
P = lambda b: ellipse_perimeter(5, b) 
A11 = P(2.5)

## Part b
g = lambda b: P(b) - 25
A12 = bisection(g, 1, 4, 1e-9, 1000)[0]
A13 = bisection(g, 1, 4, 1e-9, 1000)[1]
## Part c
x1 = np.arange(1, 4.1, 0.1) 
A14 = P(x1)
## Part d
db = 0.1
dp = np.zeros(len(x1))
for i in range(len(x1)):
    dp[i] = (P(x1[i] + db) - P(x1[i] - db)) / (2 * db)
A15 = dp    

## Part e
A16 = np.max(dp)
A17 = x1[np.argmax(dp)]

## Part f
gp = lambda b: (g(b + db) - g(b - db)) / (2 * db)
A18 = newton(g, gp, 2, 1e-9, 1000)[0]
A19 = newton(g, gp, 2, 1e-9, 1000)[1]

#plotting P(b) and P'(b)

fig2, ax2 = plt.subplots(2, 1, sharex = True)
ax2[0].plot(x1, P(x1), label = 'P(b)')
ax2[1].plot(x1, dp, label = "P'(b)", color = 'orange')
fig2.supxlabel('b')
ax2[0].set_ylabel("P(b)")
ax2[0].yaxis.set_minor_locator(ticker.MultipleLocator(1))
ax2[1].set_ylabel("P'(b)")
fig2.suptitle("P(b), P'(b) vs b")

#plotting P = 25 marker
ax2[0].plot(A18, P(A18), label = f'{A18:.4f}, {P(A18):.4f}', marker = 'o', linestyle = 'none', color = 'red')

ax2[0].grid()
ax2[1].grid()
ax2[0].legend()
ax2[1].legend()
plt.savefig("P(b), P'(b)")