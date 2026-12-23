# sort
 # example of sorting 
import numpy as np
arr = np.array([[3, 2, 1], [6, 5, 4]])
print("Original array:")
print(arr)

# Sort the array along the first axis (rows)
sorted_arr = np.sort(arr, axis=0)
print("Array sorted along the first axis:")
print(sorted_arr)

# Sort the array along the second axis (columns)
sorted_arr = np.sort(arr, axis=1)
print("Array sorted along the second axis:")
print(sorted_arr)

# np.where 
# Example of using np.where
arr = np.array([[1, 2, 3], [4, 5, 6]])
result = np.where(arr > 3, arr, 0)
print("Array with values replaced by 0 where condition is False:")
print(result)


arr2 = np.array([[1, 2, 3], [4, 5, 6]])
# Use np.where to find indices of elements greater than 3
indices = np.where(arr>3,0,1)
print("Indices of elements greater than 3:")
print(indices)


arr3 = np.array([[1, 2, 3], [4, 5, 6]])
# Use np.where to find indices of elements greater than 3
indices = np.where(arr3 > 3, arr3, 2)
print("Indices of elements greater than 3:")
print(indices)


# np.argmax --> it returns the indices of the maximum values along an axis. If the input array is multi-dimensional, it returns the indices of the maximum values along the specified axis.
# Example of using np.argmax
# axis=0 → COLUMNS (gives index per column)
max_index = np.argmax(arr, axis=0)
print("Index of max value in each column:")
print(max_index)                 # [1, 1, 1]

# axis=1 → ROWS (gives index per row)
max_index = np.argmax(arr, axis=1)
print("Index of max value in each row:")
print(max_index)                 # [2, 2]


# Similarly np.argmin() returns the indices of the minimum values along an axis. If the input array is multi-dimensional, it returns the indices of the minimum values along the specified axis.
# Example of using np.argmin
# axis=0 → COLUMNS (gives index per column)
min_index = np.argmin(arr, axis=0)
print("Index of min value in each column:")
print(min_index)                 # [0, 0, 0]

# percentile 
# Example of using percentile
arr = np.array([1, 2, 3, 4, 5])
percentile_50 = np.percentile(arr, 50)
print("50th percentile of the array:")
print(percentile_50)             # 3.0


# delete 
# Example of using np.delete
 
a = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("Original array:")
print(a)

# Delete the second row (index 1)
b = np.delete(a, 1, axis=0)
print("Array after deleting the second row:")
print(b)



# Set functions in numpy

# example of the set functions in numpy
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([4, 5, 6, 7, 8])

# Union of two arrays
union = np.union1d(arr1, arr2)
print("Union of the two arrays:")
print(union)

# Intersection of two arrays
intersection = np.intersect1d(arr1, arr2)
print("Intersection of the two arrays:")
print(intersection)

# Difference of two arrays
difference = np.setdiff1d(arr1, arr2)
print("Difference of the two arrays:")
print(difference)

# Symmetric difference of two arrays
symmetric_diff = np.setxor1d(arr1, arr2)
print("Symmetric difference of the two arrays:")
print(symmetric_diff)










