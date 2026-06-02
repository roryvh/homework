# This is a template that you can and should use for your Homework 1 solutions
# for AMATH 301. Some parts are completed for you and you will need to fill in
# others. 

############################## WRITE-UP PROBLEMS ##############################

## Problem 1 -- Remember, you do not need to understand this code!

# Import the new package
import numpy as np
import matplotlib.pyplot as plt

# First create the array "x" between-5 and 5
x = np.arange(-5, 5+0.5, 0.5)

# Then we want to plot y = x, so we define that y = x
y = x
# Now that we have both arrays plotted we can plot using "plt.plot"
plt.plot(x, y, 'k') # This creates a black line.

# Suppose we also want to highlight a few points,
# the points at which we have data, we can do so with blue markers.
plt.plot(x, y, 'bo')
plt.xlabel('x')
plt.ylabel('y')
plt.show()


## Problem 2 - copy and paste your code from the coding problems

## Problem 5
a = 0.4; b = 0.7 # I can put them on the same line using a semicolon

#Part a
A12 = (a + b)**2

#Part b
A13 = a**2 + 2 * a * b + b**2

#Part c
A14 = np.abs(A12 - A13)

#Part a (2)
print(A12==A13)

#Part b (2)
print(A14)

#Part c (2)
tolerance = 1e-15
print(A14 < tolerance)

#Part d (2)
tolerance = 1e-17
print(A14 < tolerance)
