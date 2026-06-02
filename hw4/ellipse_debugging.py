import numpy as np
import scipy.special as scipy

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
f = lambda b: P(b) - 25
A12 = bisection(f, 0, 5, 1e-10, 1000)[0]


## Part c
x1 = np.arange(1, 4, 0.1) 
A14 = P(x1)

## Part d
db = 0.1
dp = np.zeros(len(x1))
for i in range(len(x1)):
    dp[i] = (P(x1[i] + db) - P(x1[i] - db)) / 2 * db
A15 = dp

## Part e


## Part f


