"""
1. What are Magic Methods?
    Magic methods in Python are special methods that have double underscores at the beginning and end of their names.
    They are also known as dunder ("double underscore") methods. These methods are called automatically by Python in response to
    certain operations, such as creating an object, comparing objects, or printing an object.


2. Common Magic Methods
    __init__(self, ...): Called when an object is created. Used for initializing the object's attributes.
    __str__(self): Called by the str() function and the print statement to get a string representation of the object.
    __repr__(self): Called by the repr() function to get an official string representation of the object, often used for debugging.
    __eq__(self, other): Called when the == operator is used to compare two objects for equality.
    __add__(self, other): Called when the + operator is used to add two objects.

    __sub__(self, other): Called when the - operator is used to subtract two objects.
    __mul__(self, other): Called when the * operator is used to multiply two objects.
    __len__(self): Called by the len() function to get the length of the object.
    __lt__(self, other): Called when the < operator is used to compare two objects for less than.
    __gt__(self, other): Called when the > operator is used to compare two objects for greater than.
    __contains__(self, item): Called to check if an item is in the object (used with the in operator).
    __call__(self, ...): Called when the object is called as a function.

    __getitem__(self, key): Called to retrieve an item from the object using the indexing operator [].
    __setitem__(self, key, value): Called to set an item in the object using the indexing operator [].
    __delitem__(self, key): Called to delete an item from the object using the indexing operator [].
    __enter__(self): Called when entering a context (used with the with statement).
    __exit__(self, exc_type, exc_value, traceback): Called when exiting a context (used with the with statement).
    __iter__(self): Called when an iterator is requested for the object (used in for loops).
    __next__(self): Called to get the next item from an iterator (used in for loops).
    __del__(self): Called when an object is about to be destroyed (used for cleanup).
"""


# 2.1 __init__() and __str__() are both magic methods:
# class Cat:
#     def __init__(self, name, color):
#         self.name = name
#         self.color = color
#
#     def __str__(self):
#         return f'Cat name is {self.name} and his color is {self.color}'
#
# c1 = Cat('Tom', 'blue')
# print(c1)




"""
2.2  __repr__(self): Called by the repr() function to get an official string representation of the object, often used for debugging.
    
    While __str__() controls the readable, user-facing text shown when you print an object,
     __repr__() controls a more technical representation, meant for developers.
"""

class Cat:
    def __init__(self, n, c):
        self.name = n
        self.color = c

    def __repr__(self):
        return f"Cat({self.name}, {self.color})"

c1 = Cat('Tom', 'green')
print(c1)



#--> __str__() vs __repr__()
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __str__(self):
    return f"{self.name} ({self.age})"

  def __repr__(self):
    return f"Person(name={self.name!r}, age={self.age})"

p1 = Person("Emil", 36)

print(p1)
print(repr(p1))