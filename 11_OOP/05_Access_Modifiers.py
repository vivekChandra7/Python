# Access modifiers in Python are used to control how data and methods of a class can be accessed.
# Access modifiers are used to control the visibility of variables and methods in a class. They decide where and how class members can be accessed.

# In Python, there are three types of access modifiers: public, protected, and private. These access modifiers help in protecting data and improving code structure.

# Types of Access Modifiers
# Python provides three types of access modifiers:

# Public (name): These members can be accessed from anywhere in the program.
# Protected (_name): These members are meant to be used within the class and its subclasses, though they can still be accessed outside (not recommended).
# Private (__name): These members can be accessed only within the class and are not directly accessible from outside.



print("public Modifiers in Python")
# PUBLIC ACCESS MODIFIER

class Animal: 
    def __init__(self, name, age): 
        self.name = name  # Public attribute
        self.age = age    # Public attribute

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")  # Public method

wild_animal = Animal("Lion", 5)  # Creating an object of the Animal class
print(wild_animal.name)  # Accessing public attribute
print(wild_animal.age)   # Accessing public attribute
wild_animal.display_info()  # Accessing public method and attributes

print("\nprotected Modifiers in Python")


# PROTECTED ACCESS MODIFIER

class Animal:
    def __init__(self, name, age): 
        self._name = name  # Protected attribute
        self._age = age    # Protected attribute

    def _display_info(self):
        print(f"Name: {self._name}, Age: {self._age}")  # Protected method

wild_animal = Animal("Tiger", 3)  # Creating an object of the Animal class
wild_animal._display_info()  # Accessing protected method and attributes
print(f"Protected Name: {wild_animal._name}, Protected Age: {wild_animal._age}")

print("\nprivate Modifiers in Python")

# PRIVATE ACCESS MODIFIER

class Animal:
    def __init__(self, name, age): 
        self.__name = name  # Private attribute
        self.__age = age    # Private attribute

    def __display_info(self):
        print(f"Name: {self.__name}, Age: {self.__age}")  # Private method


wild_animal = Animal("Elephant", 10)  # Creating an object of the Animal class
# The following lines will raise an AttributeError because the attributes and method are private
# print(wild_animal.__name)  # This will raise an AttributeError
# print(wild_animal.__age)   # This will raise an AttributeError
# wild_animal.__display_info()  # This will raise an AttributeError

