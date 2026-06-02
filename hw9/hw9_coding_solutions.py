# This is the template for AMATH 301 Coding HW9, Spring 2026

############################## CODING PROBLEMS ##############################

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy.optimize import minimize
from sklearn.model_selection import train_test_split

#### ----- Problem 1 ----- ####
df = pd.read_csv("Motorcycle.csv")

ind_var_name = 'times'
dep_var_name = 'accel'

times = df['times'].to_numpy()
accel = df['accel'].to_numpy()

"""
fig,ax = plt.subplots()
ax.plot(times, accel)
plt.show()
"""

#### ----- Problem 2 ----- ####
# Setup neural_model and sum of squared error, as in class

def neural_model(x, params):
    A = params[0]
    neuron_params = params[1:].reshape(-1, 3)
    c = neuron_params[:, 0]
    m = neuron_params[:, 1]
    b = neuron_params[:, 2]
    
    # Ensure x is a column vector for broadcasting
    if x.ndim == 1:
        x = x[:, np.newaxis]
        
    # Ensure m and b are row vectors for broadcasting
    m = m[np.newaxis, :]
    b = b[np.newaxis, :]
    
    total = A + np.sum(c * sigma(m * x + b), axis=1)
    return total

def SSE(params, xdata, ydata):
    error = np.sum((neural_model(xdata, params) - ydata)**2)
    return error

neurons = 5

def sigma(x):
    x = np.clip(x, -500, 500)
    return 1/( 1+np.exp(-x) )

np.random.seed(8)
params_init = np.random.randn(3*neurons + 1)
params_init[0] = np.mean(accel)
optimal = minimize(lambda p: SSE(p, times, accel), params_init, method='powell')

optimal_params = optimal.x
A0 = optimal_params
#### ----- Problem 3 ----- ####
# Use train_test_split
times_train, times_test, accel_train, accel_test = train_test_split(times, accel, train_size = 0.75, random_state = 2)
A1 = times_train
A2 = accel_test
#### ----- Problem 4 ----- ####
np.random.seed(8) # Reset seed!
neurons = 5
np.random.seed(8)
params_init2 = np.random.randn(3*neurons + 1)
params_init2[0] = np.mean(accel_train)
optimal2 = minimize(lambda p: SSE(p, times_train, accel_train), params_init2, method='powell')
optimal_params2 = optimal2.x
A3 = optimal_params2

"""
fig, ax = plt.subplots()
plotting = np.linspace(times.min(), times.max(), 1000)
ax.plot(times, accel, linestyle = 'none', marker = 'o')
ax.plot(plotting, neural_model(plotting, optimal_params2))
plt.show()
"""

#### ----- Problem 5 ----- ####
# Calculate the testing error
test_error = SSE(optimal_params2, times_test, accel_test)
A4 = test_error


#### ----- Problem 6 ----- ####
# Scale the data

def norm(x):
    mu = np.mean(x)
    sigma = np.std(x)
    scaled = (x-mu) / sigma
    return scaled
scaled_times_train = norm(times_train)
A5 = scaled_times_train

#### ----- Problem 7 ----- ####
# Scale testing data
mu_train = np.mean(times_train)
sigma_train = np.std(times_train)
scaled_times_test = (times_test - mu_train) / sigma_train
A6 = scaled_times_test

#### ----- Problem 8 ----- ####
np.random.seed(8) # Reset the seed everytime!
neurons = 5
params_init3 = np.random.randn(3*neurons + 1)
params_init3[0] = np.mean(accel_train)
optimal3 = minimize(lambda p: SSE(p, scaled_times_train, accel_train), params_init3, method='powell')
optimal_params3 = optimal3.x
A7 = optimal_params3

test_error2 = SSE(optimal_params3, scaled_times_test, accel_test)
A8 = test_error2

#### ----- Problem 9 ----- ####
sigmoid_neurons = [2, 3, 4, 5, 6, 7, 8]
# Make sure to reset the seed in the for loop,
# everytime you create a random array!

test_error_array = np.zeros(7)

for i in range(len(sigmoid_neurons)):
    np.random.seed(8)
    neurons = sigmoid_neurons[i]
    params_init4 = np.random.randn(3*neurons + 1)
    params_init4[0] = np.mean(accel_train)
    optimal4 = minimize(lambda p: SSE(p, scaled_times_train, accel_train), params_init4, method='powell')
    optimal_params4 = optimal4.x

    test_error3 = SSE(optimal_params4, scaled_times_test, accel_test)
    test_error_array[i] = test_error3

A9 = test_error_array

#### ----- Problem 10 ----- ####
ReLU_neurons = [12, 16, 20, 24, 28]
# Make sure to reset seed in loop!

def RELU(x):
    x = np.clip(x, -500, 500)
    return np.maximum(0, x)

def relu_neural_model(x, params):
    A = params[0]
    neuron_params = params[1:].reshape(-1, 3)
    c = neuron_params[:, 0]
    m = neuron_params[:, 1]
    b = neuron_params[:, 2]

    if x.ndim == 1:
        x = x[:, np.newaxis]
        
    m = m[np.newaxis, :]
    b = b[np.newaxis, :]

    total = A + np.sum(c * RELU(m * x + b), axis=1)
    return total

def SSE_relu(params, xdata, ydata):
    error = np.sum((relu_neural_model(xdata, params) - ydata)**2)
    return error

relu_test_error = np.zeros(len(ReLU_neurons))

for i in range(len(ReLU_neurons)):
    np.random.seed(8)
    neurons = ReLU_neurons[i]
    params_init5= np.random.randn(3*neurons + 1)
    params_init5[0] = np.mean(accel_train)
    optimal5 = minimize(lambda p: SSE_relu(p, scaled_times_train, accel_train), params_init5, method='powell')
    optimal_params5 = optimal5.x

    test_error4 = SSE_relu(optimal_params5, scaled_times_test, accel_test)
    relu_test_error[i] = test_error4

A10 = relu_test_error


#### ----- Problem 11 ----- ####
gauss_neurons = [2, 3, 4, 5, 6, 7]
# Make sure to reset seed in loop!

def gauss(x):
    x = np.clip(x, -500, 500)
    return np.exp(-x**2)

def gauss_neural_model(x, params):
    A = params[0]
    neuron_params = params[1:].reshape(-1, 3)
    c = neuron_params[:, 0]
    m = neuron_params[:, 1]
    b = neuron_params[:, 2]

    if x.ndim == 1:
        x = x[:, np.newaxis]
        
    m = m[np.newaxis, :]
    b = b[np.newaxis, :]

    total = A + np.sum(c * gauss(m * x + b), axis=1)
    return total

def SSE_gauss(params, xdata, ydata):
    error = np.sum((gauss_neural_model(xdata, params) - ydata)**2)
    return error

gauss_test_error = np.zeros(len(gauss_neurons))

for i in range(len(gauss_neurons)):
    np.random.seed(8)
    neurons = gauss_neurons[i]
    params_init6= np.random.randn(3*neurons + 1)
    params_init6[0] = np.mean(accel_train)
    optimal6 = minimize(lambda p: SSE_gauss(p, scaled_times_train, accel_train), params_init6, method='powell')
    optimal_params6 = optimal6.x

    test_error5 = SSE_gauss(optimal_params6, scaled_times_test, accel_test)
    gauss_test_error[i] = test_error5

A11 = gauss_test_error


############################## WRITTEN PROBLEMS ##############################


### PART A ###

fig, ax = plt.subplots(3, figsize=(12, 14))
plt.tight_layout(h_pad=4, rect=[0.03, 0.03, 1, 0.96])  # increase the number for more spacing
plotting = np.linspace(times.min(), times.max(), 1000)
plotting_scaled = (plotting - mu_train) / sigma_train

""" Plot 1 """
ax[0].plot(times_train, accel_train, color = 'b', linestyle = 'none', marker = '.', label = 'Training Data')
ax[0].plot(times_test, accel_test, color = 'r', linestyle = 'none', marker = '.', label = 'Testing Data')
neurons = sigmoid_neurons[3]
np.random.seed(8)
params_init6 = np.random.randn(3*neurons + 1)
params_init6[0] = np.mean(accel_train)
optimal6 = minimize(lambda p: SSE(p, scaled_times_train, accel_train), params_init6, method='powell')
sigmoid_opt_params = optimal6.x
ax[0].plot(plotting, neural_model(plotting_scaled, sigmoid_opt_params), color = 'orange', label = f'Sigmoid Model - {neurons} Neurons')

""" Plot 2 """
ax[1].plot(times_train, accel_train, color = 'b', linestyle = 'none', marker = '.', label = 'Training Data')
ax[1].plot(times_test, accel_test, color = 'r', linestyle = 'none', marker = '.', label = 'Testing Data')
neurons = ReLU_neurons[0]
np.random.seed(8)
params_init6 = np.random.randn(3*neurons + 1)
params_init6[0] = np.mean(accel_train)
optimal6 = minimize(lambda p: SSE_relu(p, scaled_times_train, accel_train), params_init6, method='powell')
relu_opt_params = optimal6.x
ax[1].plot(plotting, relu_neural_model(plotting_scaled, relu_opt_params), color = 'orange', label = f'ReLU Model - {neurons} Neurons')


""" Plot 3 """
ax[2].plot(times_train, accel_train, color = 'b', linestyle = 'none', marker = '.', label = 'Training Data')
ax[2].plot(times_test, accel_test, color = 'r', linestyle = 'none', marker = '.', label = 'Testing Data')
neurons = gauss_neurons[3]
np.random.seed(8)
params_init6 = np.random.randn(3*neurons + 1)
params_init6[0] = np.mean(accel_train)
optimal6 = minimize(lambda p: SSE_gauss(p, scaled_times_train, accel_train), params_init6, method='powell')
gauss_opt_params = optimal6.x
ax[2].plot(plotting, gauss_neural_model(plotting_scaled, gauss_opt_params), color = 'orange', label = f'Gaussian Model - {neurons} Neurons')


""" Figure Edits """
ax[0].set_title('Sigmoid Activation')
ax[1].set_title('ReLU Activation')
ax[2].set_title('Gaussian Activation')
fig.supxlabel('Time (ms)')
fig.supylabel('Acceleration (g)')
fig.suptitle('Least SSE - Sigmoid, ReLU, Gaussian Activation Functions')

ax[0].legend()
ax[1].legend()
ax[2].legend()

plt.savefig('Least SSE - Sigmoid, ReLU, Gaussian Activation Functions')

### PART B ###

fig2, ax2 = plt.subplots(3, figsize=(12, 14))
plt.tight_layout(h_pad=4, rect=[0.03, 0.03, 1, 0.96])  # increase the number for more spacing
plotting = np.linspace(times.min(), times.max(), 1000)
plotting_scaled = (plotting - mu_train) / sigma_train

""" Plot 1 """
ax2[0].plot(times_train, accel_train, color = 'b', linestyle = 'none', marker = '.', label = 'Training Data')
ax2[0].plot(times_test, accel_test, color = 'r', linestyle = 'none', marker = '.', label = 'Testing Data')
neurons = sigmoid_neurons[0]
np.random.seed(8)
params_init6 = np.random.randn(3*neurons + 1)
params_init6[0] = np.mean(accel_train)
optimal6 = minimize(lambda p: SSE(p, scaled_times_train, accel_train), params_init6, method='powell')
sigmoid_opt_params = optimal6.x
ax2[0].plot(plotting, neural_model(plotting_scaled, sigmoid_opt_params), color = 'orange', label = f'Sigmoid Model - {neurons} Neurons')

""" Plot 2 """
ax2[1].plot(times_train, accel_train, color = 'b', linestyle = 'none', marker = '.', label = 'Training Data')
ax2[1].plot(times_test, accel_test, color = 'r', linestyle = 'none', marker = '.', label = 'Testing Data')
neurons = ReLU_neurons[2]
np.random.seed(8)
params_init6 = np.random.randn(3*neurons + 1)
params_init6[0] = np.mean(accel_train)
optimal6 = minimize(lambda p: SSE_relu(p, scaled_times_train, accel_train), params_init6, method='powell')
relu_opt_params = optimal6.x
ax2[1].plot(plotting, relu_neural_model(plotting_scaled, relu_opt_params), color = 'orange', label = f'ReLU Model - {neurons} Neurons')


""" Plot 3 """
ax2[2].plot(times_train, accel_train, color = 'b', linestyle = 'none', marker = '.', label = 'Training Data')
ax2[2].plot(times_test, accel_test, color = 'r', linestyle = 'none', marker = '.', label = 'Testing Data')
neurons = gauss_neurons[0]
np.random.seed(8)
params_init6 = np.random.randn(3*neurons + 1)
params_init6[0] = np.mean(accel_train)
optimal6 = minimize(lambda p: SSE_gauss(p, scaled_times_train, accel_train), params_init6, method='powell')
gauss_opt_params = optimal6.x
ax2[2].plot(plotting, gauss_neural_model(plotting_scaled, gauss_opt_params), color = 'orange', label = f'Gaussian Model - {neurons} Neurons')


""" Figure Edits """
ax2[0].set_title('Sigmoid Activation')
ax2[1].set_title('ReLU Activation')
ax2[2].set_title('Gaussian Activation')
fig2.supxlabel('Time (ms)')
fig2.supylabel('Acceleration (g)')
fig2.suptitle('Most SSE - Sigmoid, ReLU, Gaussian Activation Functions')

ax2[0].legend()
ax2[1].legend()
ax2[2].legend()

plt.savefig('Most SSE - Sigmoid, ReLU, Gaussian Activation Functions')

### PART C ###

fig3, ax3 = plt.subplots()
plt.tight_layout(h_pad=4, rect=[0.09, 0.03, 1, 0.96])
ax3.semilogy(sigmoid_neurons, test_error_array, linestyle = 'none', marker = 'o', label = 'Sigmoid Testing Error')
ax3.semilogy(ReLU_neurons, relu_test_error, linestyle = 'none', marker = 'o', label = 'ReLU Testing Error')
ax3.semilogy(gauss_neurons, gauss_test_error, linestyle = 'none', marker = 'o', label = 'Gaussian Testing Error')
fig3.supxlabel('Number of Neurons')
fig3.supylabel('Testing error')
fig3.suptitle('Testing Error - Sigmoid, ReLU, Gaussian Activation Functions')
ax3.legend()
plt.savefig('Testing Error - Sigmoid, ReLU, Gaussian Activation Functions')
