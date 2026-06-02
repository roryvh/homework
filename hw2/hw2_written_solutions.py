import numpy as np
import matplotlib.pyplot as plt

#problem 1

h = np.linspace(0, 1, 999) #arrays from problem 2
p = np.cos(4*h) / (np.exp(h)) + 1 # p(z) discretization using h

fig1, ax1 = plt.subplots() #make the graphs
ax1.plot(h, p, color = 'red')
ax1.set_xlabel('z')
ax1.set_ylabel('p(z)')
fig1.suptitle('discretization of p(z)')

fig1.savefig('figure1')

#problem 2

#all plots
fig, ax = plt.subplots(2,2, figsize = (10, 8))
x = np.linspace(-5, 5, 1000)
L = 1
k = 1
x_0 = 0
sigmoid = L / (1 + (np.exp(-k * (x - x_0))))
control_name = 'sigmoid'
ax[0, 0].plot(x, sigmoid, label = {control_name}) #top left
ax[0, 1].plot(x, sigmoid, label = {control_name}) #top right
ax[1, 0].plot(x, sigmoid, label = {control_name}) #bottom left
ax[1, 1].plot(x, sigmoid, label = {control_name}) #bottom right

#top left edits
L = 0.5
k = 1
x_0 = 0
sigmoid = L / (1 + (np.exp(-k * (x - x_0))))
ax[0,0].grid(True, color='grey', linewidth=1, axis='both', linestyle='-')
ax[0, 0].plot(x, sigmoid, label = f"L = {L}, k = {k}, x_0 = {x_0}")
L = 2
sigmoid = L / (1 + (np.exp(-k * (x - x_0))))
ax[0, 0].plot(x, sigmoid, label = f"L = {L}, k = {k}, x_0 = {x_0}")
#formatting
ax[0, 0].legend()
ax[0,0].set_ylabel("f(x)")


#top right edits
L = 1
k = 0.5
x_0 = 0
sigmoid = L / (1 + (np.exp(-k * (x - x_0))))
ax[0,1].grid(True, color='grey', linewidth=1, axis='both', linestyle='-')
ax[0, 1].plot(x, sigmoid, label = f"L = {L}, k = {k}, x_0 = {x_0}")
k = 2
sigmoid = L / (1 + (np.exp(-k * (x - x_0))))
ax[0, 1].plot(x, sigmoid, label = f"L = {L}, k = {k}, x_0 = {x_0}")
#formatting
ax[0, 1].legend()


#bottom left edits
L = 1
k = 1
x_0 = -1
sigmoid = L / (1 + (np.exp(-k * (x - x_0))))
ax[1,0].grid(True, color='grey', linewidth=1, axis='both', linestyle='-')
ax[1, 0].plot(x, sigmoid, label = f"L = {L}, k = {k}, x_0 = {x_0}")
x_0 = 1
sigmoid = L / (1 + (np.exp(-k * (x - x_0))))
ax[1, 0].plot(x, sigmoid, label = f"L = {L}, k = {k}, x_0 = {x_0}")
#formatting
ax[1, 0].legend()
ax[1,0].set_ylabel("f(x)")
ax[1,0].set_xlabel("x")

#bottom right edits
L = 0.5
k = -1
x_0 = 0
sigmoid = L / (1 + (np.exp(-k * (x - x_0))))
ax[1,1].grid(True, color='grey', linewidth=1, axis='both', linestyle='-')
ax[1, 1].plot(x, sigmoid, label = f"L = {L}, k = {k}, x_0 = {x_0}")
L = 0.25
k = 2
sigmoid = L / (1 + (np.exp(-k * (x - x_0))))
ax[1, 1].plot(x, sigmoid, label = f"L = {L}, k = {k}, x_0 = {x_0}")
#formatting
ax[1, 1].legend()
ax[1,1].set_xlabel("x")

#processing
fig.suptitle("Logistic functions with varying parameters k, L, x_0")
plt.show()
fig.savefig('logistic')