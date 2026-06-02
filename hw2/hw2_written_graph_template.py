import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(2,2, figsize = (10, 8))
x = np.linspace(-5, 5, 1000)

params = [
    [[1, 1, 0], [0.5, 1, 0], [2, 1, 0]],   # top left
    [[1, 1, 0], [1, 0.5, 0], [1, 2, 0]],   # top right
    [[1, 1, 0], [1, 1, -1], [1, 1, 1]],    # bottom left
    [[1, 1, 0], [0.5, -1, 0], [0.25, 2, 0]] # bottom right
]

axes = [ax[0,0], ax[0,1], ax[1,0], ax[1,1]]

for subplot_params, axis in zip(params, axes):
    axis.grid(True, color='grey', linewidth=1, axis='both', linestyle='-')
    for (L, k, x_0) in subplot_params:
        logistic = L / (1 + (np.exp(-k * (x - x_0))))
        axis.plot(x, logistic, label = f"L = {L}, k = {k}, x_0 = {x_0}")
    axis.legend()

#axis labels
ax[0,0].set_ylabel("f(x)")
ax[1,0].set_ylabel("f(x)")
ax[1,0].set_xlabel("x")
ax[1,1].set_xlabel("x")


#processing
fig.suptitle("Logistic functions with varying parameters k, L, x_0")
plt.show()
fig.savefig('logistic_array_version')