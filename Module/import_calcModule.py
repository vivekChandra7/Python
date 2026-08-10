# importing the module    
import calculate_Module

import math

# initializing variables    
num_1 = 16    
num_2 = 7    
  
# calling functions from the module    
total = calculate_Module.add(num_1, num_2)    
diff = calculate_Module.subtract(num_1, num_2)    

# printing results    
print(num_1, '+', num_2, '=', total)    
print(num_1, '-', num_2, '=', diff)    


# Python Built-in Modules 

# using the variables and functions from the imported module  
print("Pi =", math.pi)  # returns value of Pi  
print("Square root of 16 =", math.sqrt(16))  # returns square root of 16  
print("Floor value of 19.5 =", math.floor(19.5)) # returns floor value of 19.5  
print("Ceiling value of 24.7 =", math.ceil(24.7))  # returns ceiling value of 24.7  
print("Factorial of 6 =", math.factorial(6)) # returns factorial of 6   