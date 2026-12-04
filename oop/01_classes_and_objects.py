
# ==============================================
# Classes and objects
# ==============================================

"""
Object-Oriented Programming (OOP) is a programming
paradigm that uses "objects" to design applications
and computer programs. OOP allows for modeling
real-world scenarios using classes and objects.
"""

# --------------------------------------
# Class
# --------------------------------------

# A class is a blueprint for creating objects, attributes, methods

class Car:
    pass

audi = Car()
bmw = Car()

print(type(audi))
print(audi)
print(bmw)

audi.windows = 4
print(audi.windows)

# ----------------------------------------
# Instance variable and methods
# ----------------------------------------

class Dog:
    # Constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

# 1st object
dog1 = Dog("sofi", 2)

print(dog1.name)
print(dog1.age)

# 2nd object
dog2 = Dog("buddy", 3)

print(dog2.name)
print(dog2.age)

# -----------------------------------------------
# Define a class with instance method
# -----------------------------------------------

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} says woof")

dog1 = Dog("buddy", 3)
dog1.bark()

dog2 = Dog("sofi", 2)
dog2.bark()
