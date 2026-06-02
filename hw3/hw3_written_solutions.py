import numpy as np
import matplotlib.pyplot as plt
"""
# Calculate the Fibonacci Numbers
Fibonacci = np.zeros(31)
Fibonacci[1] = 1
## Part a - Calculate 31 Fibonacci numbers
for j in range(2, len(Fibonacci)):
    Fibonacci[j] = Fibonacci[j-1] + Fibonacci[j-2]

A5 = Fibonacci
A6 = Fibonacci[30] / Fibonacci[29]
phi = (1 + np.sqrt(5)) / 2
print(np.abs(A6 - phi))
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
print(A12, A13, A14)
"""

#create logistic function
x = np.linspace(0, 20, 200)
fig, ax = plt.subplots()
def logistic(ax, L, k, x0):
    y = L / (1 + np.exp(-k * (x - x0)))
    label = fr'$L = {L}$, $k = {k}$, $x_0 = {x0}$'
    ax.plot(x, y, label=label)
    ax.set_xlabel('Time (days)')
    ax.set_ylabel('Population')
    ax.set_title('Bacterial Growth')
    ax.legend()

L_values = np.array([100, 150, 80])
k_values = np.array([0.3, 0.5, 0.7])
x0_values = np.array([10, 12, 8])

for i in range(0, len(L_values)):
    logistic(ax, L_values[i], k_values[i], x0_values[i])
plt.savefig('bacterial_growth')
plt.show()