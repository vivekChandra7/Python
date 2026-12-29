
sample_string = "hii vivek "
print(sample_string)
print("Data Type:", type(sample_string))  

# python program to create multiline string  
  
# Method 1: using triple quotes ('''...''')  
str_1 = '''''Learning Python  
is fun with  
Tpoint Tech'''  
  
# Method 2: using triple quotes ("""...""")  
str_2 = """Tpoint Tech is 
the best place to learn 
Python Programming"""  
  
print("Multiline String 1:")  
print(str_1)  
print()  
print("Multiline String 2:")  
print(str_2)  



  # python program to access characters from back of the string  
  
# given string  
s = "Tpoint Tech"  
print("Given String:", s)  
  
# accessing characters using negative indexing  
print("s[-1] =", s[-1])  
print("s[-6] =", s[-6])   


# python program to access characters in a string  
  
# given string  
s = "Tpoint Tech"  
print("Given String:", s)  
  
# accessing characters using indexing  
print("s[0] =", s[0])  
print("s[9] =", s[9])     


st =  "vivek chandra"
print("st[6]= ", st[4])
print("st[-6] =", st[-6])  


# python program to slice a string  
  
# given string  
s = "Tpoint Tech"  
print("Given String:", s)  
print("s[1:5] = " , s[1:5])


# python program to delete a string  
  
# given string  
msg = "tpointtech"  
  
# using del keyword  
# del msg  
# print(msg)  # raises NameError  /


# python program to update a string  
  
# given string  
given_str = "welcome learners"  
print("Given String:", given_str)   

# replacing "learners" with "to Tpoint Tech"  
new_str_2 = given_str.replace("learners", "to Tpoint Tech")  
print ("new given string = " , new_str_2)



# python program to show string immutability  
  
# given string  
msg = "tpointtech"  
print("Given String:", msg)   

# creating a new string from given string  
msg = "T" + msg[1:6] + " T" + msg[7:]   
print("New String:", msg)  


# common string methods 

# using the len() function  
str = "vivekchandra"
print (len(str))

# upper() and lower()
# using the upper() method  
print("Uppercase String:", str.upper())  
  
# using the lower() method  
print("Lowercase String:", str.lower())  

# python program to remove spaces and replace substrings  

# given string  
str_1 = "      TpointTech    "  
print("String 1:", str_1)   

# removing spaces from both ends  
print(str_1.strip())


str_2 = "Learning Python with TpointTech is fun!"  
print("String 2:", str_2)  
  
# replacing 'fun' with 'amazing'  
print("After replacing 'fun' with 'amazing':")  
print(str_2.replace("fun", "amazing"))   


# python program to concatenate and repeat strings  
  
# given string  
str_1 = "Tpoint"  
str_2 = "Tech"  
  
# CONCATENATION: using the + operator  
str_3 = str_1 + " " + str_2  
print("Concatenated String:", str_3)  
  
# REPETITION: using * operator  
str_4 = str_1 * 4  
print("Repeated String:", str_4)   


# python program to include variables inside a string  
name = "John"  
age = 19  
city = "New York"   

# using f string 
print (f'{name} is a boy {age} years old living in {city} ')



