# Python Constructors
# Python constructors are used to initialize objects when they are created. 
# They help set initial values for the object's attributes. 


class Employee:    
    def __init__(self, name, id):    
        self.id = id    
        self.name = name    
  
    def display(self):    
        print("ID:", self.id)    
        print("Name:", self.name)    
  
# creating objects    
emp1 = Employee("John", 101)    
emp2 = Employee("David", 102)
emp3 = Employee("vivek", 10001 )    
  
# calling method    
emp1.display()    
print()    
emp2.display()   
print()
emp3.display()

print()

# Types of Constructors
# Constructors are mainly of two types:

# Non-parameterized Constructor: This constructor does not take any extra arguments except self. 
# It is used when we do not need to pass values while creating an object.

# Parameterized Constructor: This constructor takes additional parameters along with self.
#  It is used to initialize object attributes with given values at the time of object creation

print("****************************non parameterized constructor ********************** ")

class student:
    def __init__(self):
         print ("this is non - parameterized constructor")

    def show_name(self ,name):
        print("name" , name )

student1 = student()
student1.show_name("john")    





print("****************************parameterized constructor ********************** ")

class Student:    
    def __init__(self, name):    
        print("This is parameterized constructor")    
        self.name = name    
  
    def show(self):    
        print("Hello", self.name)    
  
student = Student("John")    
student.show()     


print("****************************default constructor ********************** ") 
 
class Student:  
    roll_num = 101  
    name = "Joseph"  
  
    def display(self):  
        print(self.roll_num,self.name)  
  
st = Student()  
st.display()   