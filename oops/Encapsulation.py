
# Encapsulation restricts some components of an object from being accessed directly, so that unintended interference and data corruption may be prevented.
# In Python, encapsulation is achieved by controlling access to variables using different naming conventions. These are:

# Public Attributes: Can be accessed from anywhere.
# Protected Attributes (_var): Meant for internal use, but still accessible outside (not recommended).
# Private Attributes (__var): Cannot be accessed directly from outside the class.


# example of proper encapsulation in Python:

class Account:
    def __init__(self):
        self.__balance = 0          # private — can't be touched directly

    def deposit(self, amount):      # method to safely change it
        self.__balance += amount

    def get_balance(self):          # method to safely read it
        return self.__balance

a = Account()
a.deposit(500)
print(a.get_balance())    # 500
# print(a.__balance)        # ❌ error — it's private   what you want  to  explain this is proper encapsulation example




# 1.  Access Modifiers in Python Encapsulation
print ("Public Access modifier")

class car:
    def __init__(self, brand,model):
        self.brand = brand  # public attribute
        self.model = model

    def get_brand(self):
        print(self.brand)

    def get_model(self):
        print(self.model)

obj = car("BMW", "X5")
obj.get_model()  # accessing the private attributes using the getter method
obj.get_brand()  # accessing the private attributes using the getter method



# 2.  Access Modifiers in Python Encapsulation
print ("Protected Access modifier")

class car:
    def __init__(self, brand,model):
        self._brand = brand  # protected attribute
        self._model = model

    # def get_brand(self):        
    #     print(self._brand)

    # def get_model(self):
    #     print(self._model)

obj2 = car("BMW", "X5")
print(obj2._brand)    # accessing the protected attributes directly this is not goood practice but it is possible
print(obj2._model)


# 3.  Access Modifiers in Python Encapsulation
print ("Private Access modifier")

class Animal:
    def __init__(self, name, species):
        self.__name = name  # private attribute
        self.__species = species

    def get_name(self):
        return self.__name

    def get_species(self):
        return self.__species

obj3 = Animal("Lion", "Mammal")
# print(obj3.__name)     # ❌ error — it's private you can't access private attributes directly but you can access it using getter method 
print(obj3.get_name())      # accessing the private attributes using the getter method
print(obj3.get_species())   # accessing the private attributes using the getter method











 
