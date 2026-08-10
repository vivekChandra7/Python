# showing the use of different python string methods to change case  
  
str_1 = str.upper("i love learning python")   # using upper() method  
str_2 = str.lower("PYTHON IS FUN WITH TPOINT TECH") # using lower() method  
str_3 = str.title("welcome to tpoint tech")   # using title() method  
str_4 = str.capitalize("welcome to tpoint tech")  # using capitalize() method  
str_5 = str.swapcase("Learning Python Feels Wonderful")  # using swapcase() method  
  
# printing the results  
print(str_1)  
print(str_2)  
print(str_3)  
print(str_4)  
print(str_5)  



# showing the use of different python string methods to split and join strings  
  
# Splitting strings  
text = "Learning Python is fun with Tpoint Tech."  
  
# splitting the text by spaces  
split_str = text.split()  
print("Split string:", split_str)  
  
# splitting the text by spaces, but only at the last two occurrences  
rsplit_str = text.rsplit(' ', 2)  
print("Right split string:", rsplit_str)  
  
# partitioning the text at the first occurrence of "sample"  
partition_str = text.partition("sample")  
print("Partitioned string:", partition_str)  
  
# joining strings  
list_of_str = ["Tpoint", "Tech", "offers", "best", "tutorials", "to", "learn", "Python"]  
  
# joining the list of strings with spaces  
joined_str = " ".join(list_of_str)  
print("Joined string:", joined_str)  
  
# joining the list of strings with a comma and space  
joined_str_comma = ", ".join(list_of_str)  
print("Joined string with comma:", joined_str_comma)   