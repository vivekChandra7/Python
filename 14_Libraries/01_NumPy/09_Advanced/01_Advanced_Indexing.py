
# Advance indexing in numpy

# Fancy indexing 
import numpy as np
arr = np.arange(24).reshape(6, 4)
print(arr)

# if i want to select the first and third,fourth row 

print("####")
print(arr[[0, 2, 3]])
print("####")
print(arr[: , [1, 2, 3]])

# Boolean indexing
print("####")
print(arr[arr > 10]) 
print("####")
print(arr[(arr > 10) & (arr < 20)])



