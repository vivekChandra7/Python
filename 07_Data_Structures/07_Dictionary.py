# creating a python colllection 

D = {}   # empty dictionary 

D_one = {"name":'vivek', "age" : '22' , "city" : 'patna'  }

dict_two = dict(name = "John", age = 21, city = "Havana")  # using dict()  


print(D_one)
print(D)
print(dict_two)


# accessing dictionary item 

print(dict_two["age"])
print(dict_two["city"])

# adding  items to dictionary 
 
dict_two["country"] = "india "

print(dict_two)

# deleting  Item from dictionary 

del dict_two["age"]
print(dict_two)

# changin dictionary items 

dict_two["age"]= 500
print(dict_two)


# iterate through the  dictionary 

dict_x = {  
    "Name": "Sachin",   
    "Age": 18,   
    "Gender": "Male",   
    "Profession": "Student",  
    "Country": "India"  
    }  


for key in dict_x:
    value = dict_x[key]
    print(key, "->", value )

 # finding length of  the dictionary 
print("Size of Data:", len(dict_x))   








