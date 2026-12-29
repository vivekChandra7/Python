# Pandas --> Data Analysis , manipulation tool Library in Python

# python pandas have two main objects 
# 1. Series --> 1-D array like object
# 2. DataFrame --> 2-D array like object


# topic to learn in pandas library
# 1. Series
# 2. DataFrame
# 3. Indexing and Selection
# 4. Data Cleaning and Preprocessing
# 5. Data Analysis and Visualization

import pandas as pd

# Create a Series from the list of countries
countries = ['USA', 'Canada', 'Germany', 'UK', 'France']
integers = [1, 2, 3, 4, 5]
print(countries)
print(integers)

# series -> is a class in pandas library which is used to create a series object
countries_series = pd.Series(countries)
print(countries_series)

integers_series = pd.Series(integers)
print(integers_series)


# custom index for series
marks = [90, 80, 70, 60, 50]
subjects = ['Math', 'Science', 'English', 'History', 'Geography']

marks_series = pd.Series(data=marks, index=subjects)
print(marks_series)

# using dictionary 
marks_dict = {'Math': 90, 'Science': 80, 'English': 70, 'History': 60, 'Geography': 50}
marks_series_dict = pd.Series(marks_dict, name='marks')   # name --> label of the series (becomes column heading in a DataFrame)
print(marks_series_dict)
