# ============================================================
#  NumPy - Introduction & Creating Arrays
# ============================================================

# NumPy is the fundamental package for scientific computing with Python.
# It provides a multidimensional array object (ndarray) and a large collection
# of fast routines for mathematical, logical, shape, sorting, I/O, linear
# algebra, statistical and random operations on arrays.

# Why NumPy?
# - Python lists are slow for numerical work on large data.
# - NumPy arrays are implemented in C: faster and use less memory.
# - They support vectorized operations (math on whole arrays, no loops).


# ------------------------------------------------------------
# NumPy array  vs  Python list
# ------------------------------------------------------------
# 1. NumPy arrays have a fixed size at creation (lists grow dynamically).
# 2. NumPy arrays are homogeneous - all elements must be the same data type.
# 3. NumPy arrays support vectorized (element-wise) operations without loops.
# 4. NumPy provides many built-in fast mathematical functions.


import numpy as np

# ------------------------------------------------------------
# 1. Creating arrays from a list / tuple
# ------------------------------------------------------------
list_data = [1, 2, 3, 4, 5]
np_array = np.array(list_data)
print("Array from list:", np_array)
print(type(np_array))                 # <class 'numpy.ndarray'>

tuple_data = (1, 2, 3, 4, 5)
np_array_from_tuple = np.array(tuple_data)
print("Array from tuple:", np_array_from_tuple)

# 2D and 3D arrays
b = np.array([[1, 2, 3], [4, 5, 6]])
print("2D array:\n", b)

c = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print("3D array:\n", c)

# ------------------------------------------------------------
# 2. Specifying dtype
# ------------------------------------------------------------
d = np.array([1, 2, 3], dtype=bool)
print("Array with dtype=bool:", d)

# ------------------------------------------------------------
# 3. Creating arrays with built-in functions
# ------------------------------------------------------------
# arange - like range(), step allowed
e = np.arange(0, 12, 2)
print("arange:", e)

# reshape - change the shape
f = np.arange(12).reshape(3, 4)
print("arange + reshape(3,4):\n", f)

# ones / zeros
g = np.ones((2, 3))
print("ones:\n", g)

h = np.zeros((3, 4))
print("zeros:\n", h)

# random values (0 to 1)
i = np.random.random((2, 3))
print("random:\n", i)

# linspace - evenly spaced values
j = np.linspace(0, 1, 5)
print("linspace:\n", j)

# identity matrix
k = np.identity(3)
print("identity:\n", k)
