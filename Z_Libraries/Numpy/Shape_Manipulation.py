import numpy as np 

# Shape manipulation in NumPy

a = np.array([[1, 2, 3], [4, 5, 6]])
print("originql array:\n" , a)

# reshape the array to 3x2
reshaped_a = a.reshape(3, 2)
print("reshaped array:\n", reshaped_a)



# ravel() function flattens the array into a 1D array

b = np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12]])
print("original array b:\n", b)

b.ravel()  # flatten the array
print("flattened array b:\n", b.ravel())


# Transpose of an array
# transpose() function returns a view of the array with axes transposed. means the rows became column and  column became rows 


array = np.array([[1, 2], [3, 4], [5, 6]])
print("original array:\n", array)

transposed_array = array.T
print("transposed array:\n", transposed_array)

