# This is a template that you can and should use for your Homework 2 solutions
# for AMATH 301. Some parts are completed for you and you will need to fill in
# others. 

############################## CODING PROBLEMS ##############################

# We always start with importing the modules we will need for this assignment.
# You should only use the following modules on this assignment: numpy, matplotlib
# Trying to import others may lead to attempts marked as INCORRECT on Gradescope.

import numpy as np
import matplotlib as plt
## Problem 1
A1 = np.array([0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi]) #array "x"
A2 = np.sin(A1) / (A1 + 1) #array "y"
A3 = np.array([np.cos(0) + 0, np.cos(np.pi/4) + np.pi/2, np.cos(np.pi/2) +np.pi, np.cos(3*np.pi/4) +3*np.pi / 2, np.cos(np.pi) + 2*np.pi])
## Problem 2
h = np.linspace(0, 1, 999)
A4 = h.size #h array size
A5 = np.diff(h)[0] #h increment size
A6 = h[8] 
A7 = h[1:-1] #all of h besides the first and last
A8 = h.copy()
A8[666] = 4 #setting number 667 to 4
A9 = h[h < 0.3] # trimming h for any values above 0.3
A10 = np.cos(4*h) / (np.exp(h)) + 1 # p(z) discretization using h
## Problem 3
temps = np.array([[52, 61, 47], 
                  [54, 63, 49], 
                  [49, 58, 44], 
                  [51, 60, 46]])
A11 = temps[3, 0]
A12 = temps[0:4, 2]

## Problem 4
# Step 1: Setup the random array. Don't edit. 
np.random.seed(50) 
rand_arr = np.random.rand(5000) - 0.5 
# Steps 2 and 3 go here
positive = 0
negative = 0
for x in rand_arr: # Step 4: Look at every element in rand_arr. 
    # You don't need to understand how this works yet. 
    # Step 4a & 4b go below. They should be indented one tab            
    if x > 0: positive = positive + 1
    if x < 0: negative = negative + 1

A13 = positive
A14 = negative