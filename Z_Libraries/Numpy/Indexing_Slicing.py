# ============================================================
#  NumPy - Indexing & Slicing
# ============================================================

# Indexing -> access a single element using its index position.
# Slicing  -> access a range of elements using start:stop (stop not included).

import numpy as np

# ------------------------------------------------------------
# 1D indexing & slicing
# ------------------------------------------------------------
data = np.array([1, 2, 3])

print("Indexing:")
print(data[1])          # 2  (single element)

print("Slicing:")
print(data[0:2])        # [1 2]  (index 0 and 1)
print(data[1:])         # [2 3]  (index 1 to end)
print(data[-2:])        # [2 3]  (last two)

# ------------------------------------------------------------
# 2D indexing & slicing  ->  arr[rows, columns]
# ------------------------------------------------------------
arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])

print("2D array:\n", arr)

# rows 0-1  AND  columns 1-2
print("arr[0:2, 1:3]:\n", arr[0:2, 1:3])
# [[2 3]
#  [5 6]]


