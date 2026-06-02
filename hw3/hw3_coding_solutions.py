# This is a template that you can and should use for your Homework 3 solutions
# for AMATH 301. Some parts are completed for you and you will need to fill in
# others. 

############################## CODING PROBLEMS ##############################

# We always start with importing the modules we will need for this assignment.
# You should only use the following modules on this assignment: numpy, matplotlib
# Trying to import others may lead to attempts marked as INCORRECT on Gradescope.

import numpy as np
import matplotlib.pyplot as plt

## ----- Problem 1 ----- ##

np.random.seed(7) # This makes it so we all have the same array
train_data = np.random.randn(100) * 10 # Create training array
arr1 = np.random.randn(40) * 10 + 50 # Create an array
arr2 = np.random.randn(int(1e6)) * 10 - 30 # Create an array

## Part a - write function "fit"
def fit(x):
    mean = np.mean(x)
    std = np.std(x)
    return mean, std

## Part b - write function "transform"
def transform(x):
    mean, std = fit(train_data)
    z_score = (x - mean) / (std)
    return z_score

## Part c - call function "fit"
A0 = fit(train_data)[0]
A1 = fit(train_data)[1]
## Part d - Call function "transform"
A2 = transform(train_data)
A3 = transform(arr1)
A4 = transform(arr2)
## ----- Problem 2 ----- ##
# Calculate the Fibonacci Numbers
Fibonacci = np.zeros(31)
Fibonacci[1] = 1
## Part a - Calculate 31 Fibonacci numbers
for j in range(2, len(Fibonacci)):
    Fibonacci[j] = Fibonacci[j-1] + Fibonacci[j-2]

A5 = Fibonacci
A6 = Fibonacci[30] / Fibonacci[29]
## Part b - Split between even and odd numbers
fib_even = np.array([])
fib_odd = np.array([])

for j in A5:
    if j % 2 == 0:
        fib_even = np.append(fib_even, j)
    else:
        fib_odd = np.append(fib_odd, j)

A7 = fib_even
A8 = fib_odd

## ----- Problem 3 ----- ##
## Part a
y1 = 0 # We will start off with y1 = 0 and then add to it in the loop
term = 0.1
for k in range(0, 100000):
    y1 += term
A9 = y1

y2 = 0
y3 = 0
term2 = 0.25

for k in range(0, int(1e8)):
    y2 += term
    y3 += term2
A10 = y2
A11 = y3

#part b
A12 = np.abs(10000 - y1)
A13 = np.abs(y2 - 1e7)
A14 = np.abs(2.5e7 - y3)
