# Splitting = breaking one array into several smaller arrays.

import numpy as np
a = np.array([1, 2, 3, 4, 5, 6])
print(np.split(a, 3))
# [array([1, 2]), array([3, 4]), array([5, 6])]  → 3 parts



# np.hsplit()--> function splits the array into multiple sub-arrays horizontally (column-wise).
# np.vsplit()--> function splits the array into multiple sub-arrays vertically (row-wise).

b = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8]])

print("hsplit:", np.hsplit(b, 2))   # cuts COLUMNS (left | right)
# [array([[1,2],[5,6]]), array([[3,4],[7,8]])]

print("vsplit:", np.vsplit(b, 2))   # cuts ROWS (top / bottom)
# [array([[1,2,3,4]]), array([[5,6,7,8]])]














