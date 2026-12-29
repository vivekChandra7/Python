# Python Tuples
# Last Updated : 26 Jun 2026
# Tuple is a built-in data structure in Python for storing a collection of objects. A tuple is quite similar to a Python list in terms of indexing, nested objects, and repetition; however, the main difference between both is that the tuples in Python are immutable, unlike the Python list which is mutable.



# creating a tuple  

T = (20, 'Tpointtech', 35.75, [20, 40, 60])  
print(T)   

# tuples are immutable and  each element order we can change 
# tuples created using () this braces
# T[1] = 5 
# print(T)

# Python program to show how to create a tuple  
  
# Creating an empty tuple      
empty_tpl = ()      
print("Empty tuple: ", empty_tpl)      
      
# Creating a tuple having integers      
int_tpl = (13, 56, 27, 18, 11, 23)  
print("Tuple with integers: ", int_tpl)      
      
# Creating a tuple having objects of different data types  
mix_tpl = (6, "Tpointtech", 17.43)      
print("Tuple with different data types: ", mix_tpl)      
      
# Creating a nested tuple      
nstd_tpl = ("Tpointtech", {4: 5, 6: 2, 8: 2}, (5, 3, 15, 6))      
print("A nested tuple: ", nstd_tpl)   


# Python program to show how to access tuple elements      
# Creating a tuple having six elements  
sampleTuple = ("Apple", "Mango", "Banana", "Orange", "Guava", "Berries")   
  
# accessing the elements of a tuple using indexing  
print("sampleTuple[0] =", sampleTuple[0])  
print("sampleTuple[1] =", sampleTuple[1])  
print("sampleTuple[-1] =", sampleTuple[-1])   # negative indexing  
print("sampleTuple[-2] =", sampleTuple[-2])   

# Slicing in Tuple 

# Python program to show how slicing works in Python tuples  
# Creating a tuple  

sampleTuple = ("Apple", "Mango", "Banana", "Orange", "Guava", "Berries")  
  
# Using slicing to access elements of the tuple  
print("Elements between indices 1 and 5: ", sampleTuple[1:5])  
  
# Using negative indexing in slicing  
print("Elements between indices 0 and -3: ", sampleTuple[:-3])  
  
# Printing the entire tuple by using the default start and end values  
print("Entire tuple: ", sampleTuple[:])    












