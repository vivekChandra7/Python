# ============================================================
#  NumPy - Array Operations
# ============================================================

import numpy as np

a1 = np.arange(12).reshape(3, 4)
a2 = np.arange(12).reshape(3, 4)

print("a1:\n", a1)
print("a2:\n", a2)

# ------------------------------------------------------------
# 1. Scalar / arithmetic operations (element-wise)
# ------------------------------------------------------------
print("a1 * 2:\n", a1 * 2)      # multiply each element by 2
print("a1 + 2:\n", a1 + 2)      # add 2 to each element

# ------------------------------------------------------------
# 2. Relational operations (returns a boolean array)
# ------------------------------------------------------------
print("a2 < 5:\n", a2 < 5)


a = np.array([10, 25, 3, 40, 7])
print(np.where(a > 20))    # (array([1, 3]),)  → indexes of 25 and 40

# ------------------------------------------------------------
# 3. Arithmetic between two arrays (element-wise)
# ------------------------------------------------------------
a = np.array([20, 30, 40, 50])
b = np.arange(4)
print("a - b:", a - b)
print("b ** 2:", b ** 2)
print("10 * sin(a):", 10 * np.sin(a))

# ------------------------------------------------------------
# 4. Statistical operations
# ------------------------------------------------------------
print("Statistical Operations:")
data = np.array([1, 2, 3])
print("max:", data.max())
print("min:", data.min())
print("sum:", data.sum())
print("mean:", data.mean())    # average value of the array 
print("std:", data.std())      # standard deviation of the array
print("median:", np.median(data))  # median value of the array

# ------------------------------------------------------------
# 5. Unique elements
# ------------------------------------------------------------
u = np.array([1, 2, 3, 4, 5, 1, 2, 3])
print("unique:", np.unique(u))

# ------------------------------------------------------------
# 6. Reverse an array
# ------------------------------------------------------------
arr_rev = np.array([1, 2, 3, 4, 5])
print("reversed:", np.flip(arr_rev))

# ------------------------------------------------------------
# 7. Matrix operations
# ------------------------------------------------------------
# Elementwise product -> A * B
# Matrix product      -> A @ B  or  A.dot(B)
A = np.array([[1, 1],
              [0, 1]])
B = np.array([[2, 0],
              [3, 4]])

print("Elementwise  A * B:\n", A * B)
print("Matrix       A @ B:\n", A @ B)
print("Matrix   A.dot(B):\n", A.dot(B))

# ------------------------------------------------------------
# 8. Universal functions (sin, cos, exp, ...)
# ------------------------------------------------------------
universal = np.array([0, 1, 2, 3, 4, 5])
print("sin:\n", np.sin(universal))
print("cos:\n", np.cos(universal))
print("exp:\n", np.exp(universal))


# 9. Boolean masking — filter elements using a condition

a = np.array([10, 25, 3, 40, 7])

print(a > 20)      # [False  True False  True False]  → mask
print(a[a > 20])   # [25 40]  → keeps only the True ones
print(a[a < 20])   # [10  3  7]  → keeps only the True ones


# 10 . sort an array
a = np.array([30, 10, 20, 5])
print(np.sort(a))        # [ 5 10 20 30]


# 11 dot product of two arrays
a = np.array([1, 2])
b = np.array([3, 4])
print(np.dot(a, b))      # 11  → 1*3 + 2*4 = 1



# round / floor / ceil operations
a = np.array([1.2, 2.5, 3.7])
print("round:", np.round(a))   # [1. 2. 4.]
print("floor:", np.floor(a))   # [1. 2. 3.]
print("ceil:", np.ceil(a))     # [2. 3. 4.]


