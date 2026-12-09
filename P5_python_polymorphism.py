"""
2nd key concept of oop
    The word "polymorphism" means "many forms", and in programming
    it refers to methods/functions/operators with the same name that can be executed on many objects or classes.

1. Function Polymorphism
    The len() function can be used on different types of objects, such as strings, lists, and tuples.

    1.1 String:
        For strings len() returns the number of characters.

    1.2 Tuple:
        For tuples len() returns the number of items in the tuple.

    1.3 List:
        For lists len() returns the number of items in the list.

    1.4 Dictionary:
        For dictionaries len() returns the number of key/value pairs in the dictionary.



2. Class polymorphism
    - polymorphism is often used in Class methods, where we can have multiple classes with the same method name.

    - For example, say we have three classes: Car, Boat, and Plane, and they all have a method called move():
"""

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print('Drive')

class Boat:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print('Sail')

class Plane:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print('Fly')

car1 = Car('BMW', 'X5')
boat1 = Boat('Ibiza', 'Touting 20')
plane1 = Plane('Boeing', 747)

for  a in (car1, boat1, plane1):    #--> Look at the for loop at the end. Because of polymorphism we can execute the same method for all three classes.
    a.move()

