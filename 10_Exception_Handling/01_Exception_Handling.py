# Exception Handling in Python

# An exception is an error that happens while the program is running (runtime), not when you write it. Normally an exception stops your program and prints a traceback. Exception handling lets you catch that error and decide what to do instead of crashing.

# In Python, we catch exceptions and handle them using try and except code blocks. The try clause contains the code that can raise an exception, while the except clause contains the code lines that handle the exception.


# try:        # code that MIGHT fail
# except:     # runs IF an error happens
# else:       # runs IF no error happened
# finally:    # ALWAYS runs (error or not)

try:
    num = int(input("Enter a number: "))
except ValueError:
    print("Invalid input")
else:
    print("You entered:", num)




try:
    f = open("data.txt")
    data = f.read()
except FileNotFoundError:
    print("File not found")
finally:
    print("This always runs")


 # Raise Exception              
    # raise Exception("This is an exception")




# some common exceptions in Python are:


# NameError
print(x)                        # x not defined

# TypeError
print("2" + 2)                  # can't add str + int

# ValueError
int("abc")                      # not a number

# ZeroDivisionError
print(10 / 0)

# IndexError
nums = [1, 2, 3]
print(nums[5])                  # only indexes 0-2 exist

# KeyError
student = {"name": "Vivek"}
print(student["age"])           # 'age' key not present

# AttributeError
text = "hello"
text.append("x")                # strings have no append()

# FileNotFoundError
open("data.txt")                # file missing

# ModuleNotFoundError
import somemodule               # doesn't exist

