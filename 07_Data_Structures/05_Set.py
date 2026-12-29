# What is a Set in Python?
# A set is an unordered and unindexed collection of unique elements. It does not allow duplicate values.
# Sets are mutable, which means we can add or remove elements after creation. They are useful when we need to store unique items and perform operations like union and intersection.
# Sets do not alllow duplicates 
# set itself is a mutable data types
# set do not allow mutable data types like list, dictionary, set etc. as elements of a set.
# stes have no indexing/sllicing 



# simple example to create a set using curly braces  
  
int_set = {12, 6, 7, 9, 11, 10}   # set of integers  
print(int_set)  
  
str_set = {'one', 'two', 'three', 'four', 'five'} # set of strings  
print(str_set)  
  
mixed_set = {12, 'tpointtech', 7.2, 6e2} # mixed set  
print(mixed_set)  

print()
# simple example to create a set using set() function  
  
# given list  
int_list = [6, 8, 1, 3, 7, 10, 4]  
  
# creating set using set() function  
int_set = set(int_list)  
  
print("Set 1:", int_set)  
  
# creating an empty set  
empty_set = set()  
  
print("Set 2:", empty_set)   


for num in int_list:
    print(num)


# simple example to create a set using set() function  
  
# given list  
int_list = [6, 8, 1, 3, 7, 10, 4]  
  
# creating set using set() function  
int_set = set(int_list)  
  
print("Set 1:", int_set )


# simple example to show how to add elements to the set  
  
# given set  
subjects = {'physics', 'biology', 'chemistry'}  
print("Given Set:", subjects)  
  
# adding a single element to the set  
subjects.add('maths')       # using add()  
print("Updated Set (Added single element):", subjects)  
  
# adding multiple elements to the set  
subjects.update(['computer', 'english'])      # using update()  
print("Update Set (Added Multiple elements):", subjects)   



# simple example to show how to remove elements from the set  
  
# given set  
subjects = {'physics', 'chemistry', 'english', 'biology', 'computer', 'maths'}  
print("Given Set:", subjects)  
  
# removing a specified element from the set  
subjects.remove('maths')      # using remove()  
print("Updated Set (Removed 'maths'):", subjects)  
  
# removing a specified element from the set  
subjects.discard('chemistry')      # using discard()  
print("Updated Set (Removed 'chemistry'):", subjects)  
  
# removing a random element from the set  
subjects.pop()      # using pop()  
print("Updated Set (Removed a random element'):", subjects)  
  
# removing all elements from the set  
subjects.clear()      # using clear()  
print("Updated Set (Removed all elements):", subjects)   


# 1. Union of Sets
# In mathematical terms, union of sets A and B is defined as the set of all those elements which belongs to A or B or both and is denoted by A∪B.

set_A = {1, 2, 3}     # set A  
print("Set A:", set_A)  
  
set_B = {2, 3, 4, 5}  # set B  
print("Set B:", set_B)  
      
print("\nUnion of Sets A and B:")       # union of sets  
print("Method 1:", set_A | set_B)       # using |  
print("Method 2:", set_A.union(set_B))  # using union()  

# 2. Intersection of Sets
# In mathematical terms, intersection of two sets A and B is defined as the set of all those elements which belongs to both A and B and is denoted by A∩B.

setA = {1,2,3}

setB = {1,2,3,4}

print("Intersection of set A and B: " )
print("Intersection:", setA & setB)
print("Intersection:", setA.intersection(setB))

