#Importing the math module  
import math  
#Entering the number  
num = int(input("Enter a number:"))  
#We are sqrt() function to find the square root of the number  
print(math.sqrt(num))  # Uses math module 


#Printing constant values  
print("Value of Pi Constant=", math.pi)      #Pi's constant  
print("Value of Euler's Constant=", math.e)   #Euler's constant  
print("Value of Tau's Constant=", math.tau)   #Tau's constant  
print("Value of Infinity =", math.inf)        #Infinity  
print("Value of Not a Number =", math.nan)    #Not a Number  

n = int(input("Enter a number: "))  
#returning the values of various trigonometric functions  
print("The Sine value is: ",math.sin(n))  
print("The Cosine value is: ",math.cos(n))  
print("The Tan value is: ",math.tan(n))  


functions = dir(math)    
print( functions )    

