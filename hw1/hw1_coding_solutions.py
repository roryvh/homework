# Template for HW1 Coding Solutions, AMATH 301, Spring 2026

############################## CODING PROBLEMS ##############################

# We always start with importing the modules we will need for this assignment.

import numpy as np

## Problem 1
# Part a - done for you
A1 = 3.1



# Part b
# This one is on you! Hint: "e" is implemented in numpy with np.e
A2 = 9 * np.e

# Part c
# You have to do this one! Don't do any simplifications, just write the code
# and let python do the computation for you. 
A3 = np.sin(np.pi)


## Problem 2
# Part a
A4 = np.sqrt(3*np.sin(2) + np.e**4)

# Part b
A5 = 2 * A2 - 100 * A1

## Problem 3
# Circuit resistance calculation
wire_resistance = 0.5    # Ohms
R1 = 100.0              # First resistor 
R2 = 220.0              # Second resistor 
R3 = 330.0              # Third resistor 

total_resistance = wire_resistance # Start with wire

# Combine R2 and R3 in parallel
parallel_resistance = (R2 * R3) / (R2 + R3) # Uncomment and fill in

# Add the parallel resistance to the total resistance
total_resistance = parallel_resistance + total_resistance   # Uncomment and fill in

# Add R1 to the total (in series)
total_resistance = R1 + total_resistance    # Uncomment and fill in

A6 = total_resistance # Save A6 - final result

## Problem 4
storm_speed = 18
width = 360

# Part a
A7 = storm_speed * 1.15078

# Part b
A8 = (A7 * 1609.34) / (60 * 60)

# Part c
A9 = (A8 * 60 * 60) / 1000
# Part d
A10 = 360 / A7
# Part e
A11 = A10 * 60

## Problem 5
a = 0.4; b = 0.7 # I can put them on the same line using a semicolon

#Part a
A12 = (a + b)**2

#Part b
A13 = a**2 + 2 * a * b + b**2

#Part c
A14 = np.abs(A12 - A13)