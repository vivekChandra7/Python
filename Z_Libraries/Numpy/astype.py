# converting the data type of an array using astype() method
import numpy as np
example_array = np.array([1, 2, 3, 4, 5])


# converting the data type to float

float_array = example_array.astype(float)
print("Original array:", example_array)
print("Converted array:", float_array)
print("Data type of original array:", example_array.dtype)
print("Data type of converted array:", float_array.dtype)
