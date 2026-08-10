# 1) append() Function
#The append() method in Python allows us to add an element at the end of the list.

# python program to show the use of list append() method  
  
# creating a list  
list_of_fruits = ['apple', 'mango', 'banana', 'orange', 'guava']  
  
# printing the list  
print("List of Fruits:", list_of_fruits)  
  
# using the append() method  
list_of_fruits.append('grapes')  
  
# printing the updated list  
print("Updated List of Fruits:", list_of_fruits)


# 2) extend() Function
#The extend() method in Python allows us to append all the elements from an iterable (list, tuple, set, etc.) at the end of the list. 

# python program to show the use of list extend() method  
  
# initializing the lists  
shopping_list = ['milk', 'bread', 'butter']  
new_items = ['eggs', 'apples', 'coffee']  
  
# printing the lists  
print("Old Shopping List:", shopping_list)  
print("New Items:", new_items)  
  
# using the extend() method  
shopping_list.extend(new_items)  
  
# printing the updated list  
print("Updated Shopping List:", shopping_list)  


#3) insert() Function
# The insert() method in Python allows us to insert an the elements at a specified position in the list.
# python program to show the use of list insert() method  
  
# initializing the list  
shopping_list = ['milk', 'bread', 'butter', 'coffee']  
  
# printing the list  
print("Old Shopping List:", shopping_list)  
  
# using the insert() method  
shopping_list.insert(2, 'eggs')  
  
# printing the updated list  
print("New Shopping List:", shopping_list)  

# 4) remove() Function
# The remove() method in Python allows us to remove the first occurrence of the specified element from the list.

# python program to show the use of list remove() method  
  
# initializing the list  
shopping_list = ['milk', 'bread', 'eggs', 'butter', 'coffee']  
  
# printing the list  
print("Old Shopping List:", shopping_list)  
  
# using the remove() method  
shopping_list.remove('butter')  
  
# printing the updated list  
print("New Shopping List:", shopping_list)  


# One list for all methods

numbers = [10, 20, 30, 20, 40, 50]

print("Original List:", numbers)

# remove()
numbers.remove(20)
print("After remove(20):", numbers)

# pop()
removed = numbers.pop()
print("Removed using pop():", removed)
print("After pop():", numbers)

# index()
position = numbers.index(30)
print("Index of 30:", position)

# count()
count_20 = numbers.count(20)
print("Count of 20:", count_20)

# sort()
numbers.sort()
print("After sort():", numbers)

# reverse()
numbers.reverse()
print("After reverse():", numbers)

# copy()
new_list = numbers.copy()
print("Copied List:", new_list)

# clear()
numbers.clear()
print("After clear():", numbers)