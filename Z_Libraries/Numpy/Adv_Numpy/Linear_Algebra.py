# ============================================================
#  NumPy - Linear Algebra (np.linalg)
# ============================================================
# np.linalg provides linear algebra operations on matrices.
# These are the math building blocks behind machine learning.

import numpy as np

A = np.array([[2, 1],
              [1, 3]])
B = np.array([[1, 2],
              [3, 4]])

print("Matrix A:\n", A)
print("Matrix B:\n", B)

# 1. Matrix multiplication (dot / @)
print("A @ B:\n", A @ B)

# 2. Transpose -> rows become columns
print("Transpose of A:\n", A.T)

# 3. Determinant -> a single number describing the matrix
print("Determinant of A:", np.linalg.det(A))

# 4. Inverse -> the matrix that "undoes" A  (A @ inv(A) = identity)
inv_A = np.linalg.inv(A)
print("Inverse of A:\n", inv_A)
print("A @ inverse(A):\n", np.round(A @ inv_A))   # should be the identity matrix

# 5. Solve a system of linear equations:  A x = b
#    2x + 1y = 8
#    1x + 3y = 13
b = np.array([8, 13])
x = np.linalg.solve(A, b)
print("Solution [x, y]:", x)

# 6. Rank -> number of independent rows/columns
print("Rank of A:", np.linalg.matrix_rank(A))

# 7. Eigenvalues and eigenvectors (used in PCA, ML)
values, vectors = np.linalg.eig(A)
print("Eigenvalues:", values)
print("Eigenvectors:\n", vectors)
