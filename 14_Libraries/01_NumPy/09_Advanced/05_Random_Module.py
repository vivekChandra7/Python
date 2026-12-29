# ============================================================
#  NumPy - Random Module (np.random)
# ============================================================
# np.random is used to generate random numbers.
# Useful for sampling data, shuffling, simulations, and
# initializing values in machine learning.

import numpy as np

# 1. rand() -> random float(s) between 0 and 1
print("rand():", np.random.rand())          # one random float
print("rand(3):", np.random.rand(3))        # 1D array of 3 randoms
print("rand(2,3):\n", np.random.rand(2, 3)) # 2x3 array of randoms

# 2. randint(low, high, size) -> random integers (high is EXCLUDED)
print("randint(1,10):", np.random.randint(1, 10))          # one int 1-9
print("randint(1,10,5):", np.random.randint(1, 10, 5))     # 5 ints
print("randint(1,10,(2,3)):\n", np.random.randint(1, 10, (2, 3)))  # 2x3 grid

# 3. randn() -> random numbers from a normal distribution (mean 0, std 1)
print("randn(3):", np.random.randn(3))

# 4. choice() -> pick random element(s) from an array
a = np.array([10, 20, 30, 40])
print("choice:", np.random.choice(a))       # one random element
print("choice 2:", np.random.choice(a, 2))  # 2 random elements

# 5. shuffle() -> reorder an array randomly (in place)
b = np.array([1, 2, 3, 4, 5])
np.random.shuffle(b)
print("shuffled:", b)

# 6. seed() -> makes random numbers REPRODUCIBLE
# Same seed -> same "random" result every run.
# Important in ML so experiments give the same output each time.
np.random.seed(42)
print("seeded randint:", np.random.randint(1, 100, 3))   # same result every run
