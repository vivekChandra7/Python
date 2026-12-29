# series attributes are used to get the information about the series object
# attributes have no () --> marks.size      methods have () --> marks.head()

import pandas as pd

marks = pd.Series([1, 2, 3, 4, 5], name='My Series')

# size --> number of elements
print(marks.size)

# dtype --> data type of the values
print(marks.dtype)

# name --> name of the series
print(marks.name)

# is_unique --> True if all the values are different
print(marks.is_unique)

# index --> labels of the series
print(marks.index)

# values --> data of the series as an array
print(marks.values)
