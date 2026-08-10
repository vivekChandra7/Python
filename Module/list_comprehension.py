# What is Python List Comprehension?
# List comprehension is a compact way to create a new list from an existing iterable (such as a list, tuple, or string).
#  It allows you to apply expressions, conditions, and filters within a single line. 

numlist= [4,32,6,76,12,37,52]  
square  = [sol**2 for sol in numlist]
print(square)



# What is Python List Comprehension?
# List comprehension is a compact way to create a new list from an existing iterable (such as a list, tuple, or string). 
# It allows you to apply expressions, conditions, and filters within a single line.


# given list  
car = ['tata', 'honda', 'toyota', 'hyundai', 'skoda', 'suzuki', 'mahindra', 'BMW', 'Mercedes']  
# making a new list with condition  
new_carlist = [x for x in car if 'a' in x]        
# printing new list  
print(new_carlist)   

