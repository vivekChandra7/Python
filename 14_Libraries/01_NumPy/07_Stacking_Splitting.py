
# Stacking --> Is a process of combining multiple arrays along a new axis. In NumPy, stacking can be done using functions like `np.stack()`, `np.hstack()`, and `np.vstack()`.
import numpy as np

a1 = np.arange(12).reshape(3, 4)
a2 = np.arange(12, 24).reshape(3, 4)


print ("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
print (np.hstack((a1, a2)))  # Horizontal stacking


print ("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
print (np.vstack((a1, a2)))  # Vertical stacking



# spliting --> Is a process of dividing an array into multiple sub-arrays. In NumPy, splitting can be done using functions like `np.split()`, `np.hsplit()`, and `np.vsplit()`.

print ("Splitting an array into multiple sub-arrays horizontally:")
arr = np.arange(12).reshape(3, 4)
print(arr)

print(np.hsplit(arr, 2))  # Horizontal splitting into 2 sub-arrays

print ("splitting an array into multiple sub-arrays vertically:")
print(np.vsplit(arr, 3))  # Vertical splitting into 3 sub-arrays

