# What is Inheritance in Python?

# Inheritance is where one class
# inherits properties and methods from another class.


# Parent / Base class
class Animal:
    def speak(self):
        print("Animal is speaking")


# Child / Derived class
class Dog(Animal):
    def bark(self):
        print("Dog is barking")


# Creating object
d = Dog()

d.bark()
d.speak()

print()

print("multi- level inheritance ")

print()

# Python Multi-Level inheritance
# Multi-level inheritance occurs when a class inherits from another class, which itself inherits from another class.
#  This creates a chain of inheritance. Python allows multiple levels of inheritance without any fixed limit.


class Animal():
    def speaks(self):
        print ("animal is speaking")

class Dog(Animal):
    def barkk(self):
       print("dog is barking")

class dogChild(Dog):
    def eating(self):
        print("puppy is crying  is eating")

child = dogChild()
child.barkk()
child.speaks()
child.eating()


# Python Multiple inheritance
# Multiple inheritance allows a class to inherit from more than one parent class. 
# This means a child class can use the properties and methods of multiple base classes


class calculation1:
    def summation (self , a, b ):
        return a+b;
class calculation2:
    def multiplication (self ,a, b):
        return a*b;

class derived( calculation1,calculation2):
    def divide(self, a,b):
        return (self ,a/b)

object = derived()

print(object.summation(10,20))
print(object.multiplication(10,20))
print(object.divide(10,20))




