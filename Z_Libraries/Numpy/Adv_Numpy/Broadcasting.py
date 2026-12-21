#  Broadcasting --> The term broadcasting describes how numpy treats arrays with different shapes during arithmetic operations.
#  Subject to certain constraints, the smaller array is "broadcast" across the larger array so that they have compatible shapes.
#  Broadcasting provides a means of vectorizing array operations so that looping occurs in C instead of Python.
#  It does this without making needless copies of data and usually leads to efficient algorithm implementations.


# example of broadcasting
import numpy as np

# Create a 2D array
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("Original array:")
print(arr)

# Add a scalar to the array
print("Array + 10:")
print(arr + 10)

# Add a 1D array to the 2D array
arr1d = np.array([1, 2, 3])
print("Array + [1, 2, 3]:")
print(arr + arr1d)


# there are three rules of broadcasting:
# 1. If the two arrays have the same shape, then the operation is applied element-wise.
# 2. If the two arrays have different shapes, then the smaller array is broadcast to match the shape of the larger array.
# 3. If the two arrays have different shapes and cannot be broadcast together, then a ValueError is raised. 

print("Broadcasting rules:")

a= np.arange(12).reshape(3, 4)
b= np.arange(3)

print("Array a:")
print(a)
print("Array b:")
print(b)
print("a + b:" )
print(a + b)


