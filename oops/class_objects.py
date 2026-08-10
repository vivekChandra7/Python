# Class:

# A class is a blueprint used to create objects. 
# It defines the properties (data) and behaviors (methods) that the objects will have.
#  These attributes and methods can be accessed using dot notation.

# Object:

# An object is an instance of a class. It represents a real-world entity and contains its own data along with the methods defined in the class.
#  For example, an object car_one created from the class Car is an instance of that class.

# how to create class and object
#
# creating a class
class Car:
    car_type = "Toyota"

    def show_type(self):
        print("Car type:", self.car_type)


car1 = Car()

car1.show_type()

        
# creating a object 

class Car:    
    car_type = "Sedan"    
  
# creating an object    
honda_city = Car()    
  
# accessing attribute    
print(honda_city.car_type)    


print("**************************************************") 

class student:
    def  __init__(self , name , age ):
        self.name = name
        self.age = age 
    def display_info(self):     # method  
        print(f"Employer: {self.name} - {self.age}")  
students1 = student("chandra", "20" )
students2 = student("shivam","35")

students1.display_info()
students2.display_info()


# The __init__() Function
# The __init__() function is a special constructor method in Python that is automatically called when an object is created.
#  It is used to initialize the attributes of the object.

class Car:            # Class defined  
    car_type = "Sedan"  # Class attribute  
    def __init__(self, car_name, engine): #__init__()  function  
        self.car_name = car_name  # Instance attribute  
        self.engine = engine   # Instance attribute  
car1 = Car("HondaCity", 250)  
print(car1.car_name)   
print(car1.engine) 


# The self Parameter
# The self is used inside class methods to refer to the current instance of the class.
#  It allows us to access the attributes and methods of that object.


class Car:  
    def __init__(self, car_name, engine):    
        self.car_name = car_name   
        self.engine = engine  
    def run(self):  #self parameter  
        print(f"{self.car_name} is running well")  
# Creating an instance of Car  
car1 = Car("HondaCity", 250)  
car1.run()   

print("*************************************************")

# The __str__() Method
# The __str__() method is used to define a custom string representation of an object. It controls what is displayed when we print the object. 

class car:
    def __init__(self ,carname , kmsdriven):
        self.carname = carname 
        self.kmsdriven = kmsdriven

# _str_ method
    def __str__(self):
        return f"{self.carname} is  {self.kmsdriven} kilometeres driven"

car1 = car("hundai",5000)
car2 = car("swift dzire", 15000)

print(car1)
print(car2)







