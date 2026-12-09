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

# class Car:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
#
#     def move(self):
#         print('Drive')
#
# class Boat:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
#
#     def move(self):
#         print('Sail')
#
# class Plane:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
#
#     def move(self):
#         print('Fly')
#
# car1 = Car('BMW', 'X5')
# boat1 = Boat('Ibiza', 'Touting 20')
# plane1 = Plane('Boeing', 747)
#
# for  a in (car1, boat1, plane1):    #--> Look at the for loop at the end. Because of polymorphism we can execute the same method for all three classes.
#     a.move()





"""
3. Inheritance Class Polymorphism
    What about classes with child classes with the same name? Can we use polymorphism there?
    
    Yes. If we use the example above and make a parent class called Vehicle, and make Car, Boat, Plane child classes of Vehicle, 
    the child classes inherits the Vehicle methods, but can override them.
"""

# class Vehicle:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
#
#     def move(self):
#         print("Move!")
#
#
# class Car(Vehicle):
#     pass
#
#
# class Boat(Vehicle):
#     def move(self):
#         print('sail!')
#
#
# class Plane(Vehicle):
#     def move(self):
#         print('Fly!')
#
#
# car1 = Car('Ford', 'Mustang')
# boat1 = Boat('Ibiza', 'Touting 20')
# plane1 = Plane('Boeing', '747')
#
# for a in (car1, boat1, plane1):
#     print(a.brand, a.model)
#     a.move()

"""
Child classes inherits the properties and methods from the parent class.

In the example above you can see that the Car class is empty, but it inherits brand, model, and move() from Vehicle.

The Boat and Plane classes also inherit brand, model, and move() from Vehicle, but they both override the move() method.

Because of polymorphism we can execute the same method for all classes.
"""


#-----------------------------------------------------------------------------------------------------------------------




"""
4. Method Overriding (Polymorphism through classes)
    Suppose you have two classes, Dog and Cat, both of which have a speak() method, but they produce different sounds.
"""

# class Dog:
#     def speak(self):
#         return "Dog says ঘেউ ঘেউ!"
#
# class Cat:
#     def speak(self):
#         return "Cat says মিউ মিউ!"
#
# annimals = [Dog(), Cat()]
#
# for annimal in annimals:
#     print(annimal.speak())







"""
2. Duck Typing (The most common form in Python)
    There is a famous saying in Python: "If it walks like a duck and quacks like a duck, then it must be a duck."
    
    In other words, rather than looking at an object's actual class or inheritance, Python simply checks 
    if it possesses the required methods or attributes; if it does, Python can use it.
"""

class Bird:
    def move(self):
        return "Flying with wings spread"


class Fish:
    def move(self):
        return "It is swimming by moving its fins."


def start_moving(creature):
    print(creature.move())

start_moving(Bird())
start_moving(Fish())