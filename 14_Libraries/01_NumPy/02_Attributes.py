import numpy as np

a1 = np.arange(10 , dtype=np.int32)
a2 = np.arange(12,dtype=np.float32).reshape(3,4)
a3 = np.arange(8).reshape(2,2,2)

print(a3)



print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
# ndim 
print(a1.ndim)
print(a2.ndim)
print(a3.ndim)

# shape 

print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
 
print(a1.shape)
print(a2.shape)
print(a3.shape)  # output: (2, 2, 2) means 2 arrays, each containing 2 rows and 2 columns.

print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")

# size
print(a1.size)
print(a2.size)
print(a3.size)

# itemsize 

print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
print(a1.itemsize)


# dtype 

print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
print(a1.dtype)
print(a2.dtype)
print(a3.dtype)












 