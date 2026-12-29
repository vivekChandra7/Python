
# How the numpy library is faster than the normal python list for addition of two arrays

list1 = [i for i in range(10000000)]
list2 = [i for i in range(10000000, 20000000)] 
list3 = []

import time

start = time.time()
for i in range(len(list1)):
    list3.append(list1[i] + list2[i])
end = time.time()

print(time.time() - start)  # Time taken for list addition


print("using numpy for addition of two arrays")

# using numpy for addition of two arrays
import numpy as np
start = time.time()
arr1 = np.array(list1)
arr2 = np.array(list2)
arr3 = arr1 + arr2

print(arr3) 
end = time.time()
print(time.time() - start)  # Time taken for numpy addition
