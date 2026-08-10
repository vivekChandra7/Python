# defining a function    
def welcome():    
    print("Hello, Users! Welcome to Tpoint Tech!!")    
welcome()


# function with arguments 

def hello(Name):
    print(f"hello {Name}  how aree u whats going on")
hello("vivek")


# 2. Default Arguments 

def default(name = "vivek"):
    print(f"hii {name}")

default()

# 3 keyword arguments 
def greet(name,message):
   print(f"{name} , and  {message} is.  ")
greet(name= "vivek", message="sdfdfddaf")

# 4. Arbitrary Arguments

def greet (*names):
    for name in names:
     print(f" {name } welcome to channel " )
greet("vivek","shivam","bob")


# returning multiple values 
def calculate(a,b):
   return a+b,a-b
sum_result , diff_result = calculate(10,12)
print(f"Sum:{sum_result},diff : {diff_result}")




# lambda   function  
# Python lambda functions are used to create small, simple functions without giving them a name
# syntax 
# lambda arguments : expression  


#using lambda function  
  
n = lambda x : x + 10  
  
#printing the output, and 10 is the value of x  
  
print(n(10))  

# x and y are arguments    
n = lambda x, y: x * y    
  
# calling the function    
print(n(2, 10)) 


