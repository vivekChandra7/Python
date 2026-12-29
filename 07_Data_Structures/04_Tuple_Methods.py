
#The count() method is a built-in method that allows us to count how many times a specific element appears in a tuple. It takes the element as an argument and returns the number of its occurrences in the tuple. 

# Tuple methods: count() and index()

fruits = ("Apple", "Mango", "Banana", "Orange", "Mango", "Guava", "Mango")

print("Original Tuple:", fruits)

# count() - Counts how many times "Mango" appears
print("Count of Mango:", fruits.count("Mango"))

# index() - Finds the first occurrence of "Mango"
print("Index of Mango:", fruits.index("Mango")) 