print("Hello, World!")


x = 10  # Integer literal  
print(x)   

# initializing variables  
a = 10  
print(a, '->', type(a))    
  
b = 'TpointTech'    
print(b, '->', type(b))    

#  python indentation
if 9 > 5:  
  print("9 is greater than 5")      # proper indentation  
  print("This is part of the if block")  
print("This is outside the if block")  


# python comments 
# This is a single-line comment  
  
"""This is a multi-line comment. 
It can span multiple lines. 
"""  
  
def addition():  
  # This is a comment inside a function  
  a = 10  # This is an inline comment  
  '''''This is a multi-line string, often used for documentation. 
  It can also serve as a multi-line comment. 
  '''  
  b = 14  
  print("Sum of a and b is", a + b)  
  
addition()  


# taking input from user  
# fname = input("Enter your first name: ")  
# lname = input("Enter your last name: ")  
  
# print("Welcome,", fname, lname)  


# operators in python 

a = 46    # Initializing the value of a      
b = 4     # Initializing the value of b      
    
print("For a =", a, "and b =", b,"\nCalculate the following:")    
    
# printing different results    
print('1. Addition of two numbers: a + b =', a + b)      
print('2. Subtraction of two numbers: a - b =', a - b)      
print('3. Multiplication of two numbers: a * b =', a * b)      
print('4. Division of two numbers: a / b =', a / b)      
print('5. Floor division of two numbers: a // b =',a // b)      
print('6. Reminder of two numbers: a mod b =', a % b)      
print('7. Exponent of two numbers: a ^ b =',a ** b)    



# Variable 'a' stores the integer value 17  
a = 17  
  
# Variable 'name' stores the string "Daisy"  
name = "Daisy"    
  
print(a)  
print(name)   


# assigning 82 to var_one  
var_one = 82  
  
print(var_one)   


# assigning same value to multiple variables  
var_1 = var_2 = var_3 = 182  
  
print("Variable 1:", var_1)  
print("Variable 2:", var_2)  
print("Variable 3:", var_3)  
# assigning different values to multiple variables  
var_1, var_2, var_3 = 182, 'Tpointtech', '19.5'  
  
print("Variable 1:", var_1)  
print("Variable 2:", var_2)  
print("Variable 3:", var_3)  

# type casting  
var_1 = 9     # int  
  
# implicit type casting  
var_2 = var_1 / 4  
print(var_2)  # int -> float  
  
# explicit type casting  
var_2 = int(var_2)  
print(var_2)  # float -> int 


# determining the type of the variables  
  
# initializing variables of different data types  
var_w = 18            # int  
var_v = 82.6          # float  
var_x = 'Tpoint Tech' # string  
var_y = True          # boolean  
var_z = [4, 1, 8, -5] # list  
  
# printing their types using type() function  
print(var_w, '->', type(var_w))  
print(var_v, '->', type(var_v))  
print(var_x, '->', type(var_x))  
print(var_y, '->', type(var_y))  
print(var_z, '->', type(var_z))  

# initializing a variable  
var_1 = 10  
  
# printing info  
print(var_1)        # printing value of var_1  
print(type(var_1))  # printing data type of var_1  


# simple python program to show how to initialize a list  
  
# creating a list  
list_1 = [1, 0.5, 'hello', 1+5j, 1.7e2, -12, 'welcome'] # different types of elements  
  
# printing details  
print("Initialized List:", list_1) # printing elements of the list  
print("Data Type:", type(list_1)) # printing data type  

# simple python program to show how to initialize a tuple  
  
# creating a tuple
# Tuples are immmutable   
tuple_1 = (1, 0.5, 'hello', 1+5j, 1.7e2, -12, 'welcome') # different types of elements  
  
# printing details  
print("Initialized tuple:", tuple_1) # printing elements of the tuple  
print("Data Type:", type(tuple_1)) # printing data type   





