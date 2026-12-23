import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-10, 10, 100)

# First graph: y = x
# y = x
# plt.plot(x, y)
# plt.show()

# Second graph: y = cos(x)
y = np.cos(x)
plt.plot(x, y)
plt.show()
