# Iterators in Python
# An iterator is an object that can be iterated upon, meaning that you can traverse through all the values. Technically, an iterator is any object which implements the __iter__() and __next__() methods.
#An iterators cannot load all the values at once, it loads one value at a time. This is memory efficient and allows for processing large datasets.


# example of an iterator in Python:


numbers = [1, 2, 3, 4, 5]
 
# Create an iterator from the list
num_iter = iter(numbers)

# Iterate through the values
print(next(num_iter))  # Output: 1
print(next(num_iter))  # Output: 2
print(next(num_iter))  # Output: 3
print(next(num_iter))  # Output: 4
print(next(num_iter))  # Output: 5

# wiithout using next() function, we can also use a for loop to iterate through the values of an iterator:

# List — stores ALL values in memory
nums = [x for x in range(1000000)]   # 1 million items in RAM

# Iterator — stores only one at a time
it = iter(range(1000000))            # almost no memory
print(next(it))   # makes 0 only when asked
