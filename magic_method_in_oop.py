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
    __hash__(self): Called by the hash() function to get a hash value for the object (used in sets and dictionaries).
"""
from traceback import print_tb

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

# class Cat:
#     def __init__(self, n, c):
#         self.name = n
#         self.color = c
#
#     def __repr__(self):
#         return f"Cat({self.name}, {self.color})"
#
# c1 = Cat('Tom', 'green')
# print(c1)



#--> __str__() vs __repr__()
# class Person:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age
#
#   def __str__(self):
#     return f"{self.name} ({self.age})"
#
#   def __repr__(self):
#     return f"Person(name={self.name!r}, age={self.age})"
#
# p1 = Person("Emil", 36)
#
# print(p1)
# print(repr(p1))







"""
2.3 __eq__(self, other): Called when the == operator is used to compare two objects for equality.
    By default, if you use the '==' operator between two objects of a custom class, Python does not compare their internal data or values;
    instead, it checks whether they occupy the same location in memory (i.e., their identity)—much like the 'is' operator. 
    Consequently, even if the internal values are identical, the result will be 'False'.

    To resolve this, you must define an '__eq__()' method within the class.
    This allows Python to determine which specific attributes should be used to decide whether two objects are considered equal.


    '==' checks whether the values of objects are equal (__eq__), 
    whereas 'is' checks whether two variables refer to the same object in memory.
"""

#--> Without __eq__(), two objects with identical values are still not considered equal.

# class Student:
#     def __init__(self, n, r):
#         self.name = n
#         self.roll = r
#
# s1 = Student('Tom', 102)
# s2 = Student('Tom', 102)
# print(s1 == s2)


#--> Add a __eq__() method that defines that two objects are equal if the values are equal.

# class Student:
#     def __init__(self, n, r):
#         self.name = n
#         self.roll = r
#
#     # Here, 'self' is the object on the left, and 'other' is the object on the right.
#     def __eq__(self, other):
#         if isinstance(other, Student):
#             return self.name == other.name and self.roll == other.roll
#         return False
#
# s1 = Student('Tom', 102)
# s2 = Student('Tom', 102)
# s3 = Student('cat', 100)
#
# print(s1 == s2) # Output: True (because both the name and the roll are the same)
# print(s2 == s3) # Output: False
# print(s1 is s2) # Output: False (because they are two distinct objects in memory)





"""
2.4 __add__(self, other): Called when the + operator is used to add two objects.
    Magic methods can control what happens when you use an operator, like +, on your own objects. This is called operator overloading.
    
    
    NOTE: Without __add__(), writing p1 + p2 would raise a TypeError, since Python would not know how to add two Person objects.
"""

# class Person:
#     def __init__(self, n, a):
#         self.name = n
#         self.age = a
#
#     def __add__(self, other):
#         return self.age + other.age
#
# p1 = Person('Tomas', 4)
# p2 = Person('July', 5)
#
# print(p1 + p2)


#---> Anther instance
# class Box:
#     def __init__(self, w):
#         self.weight = w
#
#     def __add__(self, other):
#         return self.weight + other.weight
#
# b1 = Box(5)
# b2 = Box(6)
#
# print(f"Added Boxes: {b1 + b2}")






"""
2.5 __len__(self): Called by the len() function to get the length of the object.
    The '__len__()' method determines the length of an object or the number of elements it contains.
    
    The 'len()' function works out of the box for types like 'list', 'str', or 'dict'. 
    However, if you try to use 'len(obj)' directly on an object of a custom class, it results in a 'TypeError'. 
    By defining '__len__()', you allow Python to understand exactly what is meant by the "size" of your object.
"""

# class Playlist:
#     def __init__(self, songs):
#         self.songs = songs
#
#     def __len__(self):
#         return len(self.songs)
#
# p1 = Playlist(['song-a', 'song-b', 'song-c'])
# print(len(p1))






"""
2.6 __lt__(self, other): Called when the < operator is used to compare two objects for less than.
    When you use the '<' operator between two objects of a custom class, Python doesn't know which attribute to use for comparison—this results in a 'TypeError'. 
    By implementing '__lt__()', you enable comparisons, which also allows you to sort objects within a list using 'sort()' or 'sorted()'.
"""

# class Student:
#     def __init__(self, n, m):
#         self.name = n
#         self.marks = m
#
#     def __lt__(self, other):
#         if not isinstance(other, Student):
#             return NotImplemented
#         return self.marks < other.marks
#
#     def __repr__(self):
#         return f"Student({self.name!r}, {self.marks})"
#
# s1 = Student('curl', 95)
# s2 = Student('shadow', 97)
#
# print(s1 < s2)
# print(sorted([s2, s1]))





"""
2.7 __contains__(self, item): Called to check if an item is in the object (used with the in operator).
    '__contains__()' defines the behavior of the 'in' (and 'not in') operators. When you write 'x in obj', Python internally calls 'obj.__contains__(x)'.
"""

# class Playlist:
#     def __init__(self, songs):
#         self.songs = songs
#
#     def __contains__(self, item):
#         return item in self.songs
#
# p1 = Playlist(['song-a', 'song-b', 'song-c'])
# print('song-a' in p1)
# print('song-k' not in p1)




"""
2.8 __call__(self, ...): Called when the object is called as a function.
    Standard functions execute from scratch every time they are called; however, there are times when you need something that can be invoked like a function while also maintaining internal state (such as data or configuration). 
    In such cases, implementing the '__call__()' method within a class provides a clean solution.
"""

# class ClickCounter:
#     def __init__(self):
#         self.clicks = 0
#
#     def __call__(self):
#         self.clicks += 1
#         return self.clicks
#
# button_clicks = ClickCounter()
#
# print(button_clicks())
# print(button_clicks())
# print(button_clicks())

"""
NOTE: button_clicks is an object, not a function - but __call__() lets you use it with the same () syntax as a function.

      Unlike a regular function, it remembers its own state between calls, so the count keeps going up each time it is called.
"""


#---> Anther Instance
# class Multiplier:
#     def __init__(self, factor):
#         self.factor = factor
#
#     def __call__(self, value):
#         return self.factor * value
#
# double = Multiplier(2)
# triple = Multiplier(3)
#
# print(double(5))
# print(triple(5))

"""
__init__() vs __call__(): Executing Multiplier(2) triggers __init__() and creates an object. 
Subsequently, executing double(5) triggers __call__().
"""




# attempt = প্রচেষ্টা/ assume = ধরে নেওয়া/ Invoke = আহ্বান করা

"""
2.9 __hash__(self): Called by the hash() function to get a hash value for the object (used in sets and dictionaries).
    The '__hash__()' method generates an integer hash value for an object. 
    This method is invoked behind the scenes when 'hash(obj)' is called, when an object is added to a 'set', or when it is used as a key in a 'dict'.
    
    Sets and dictionaries use hash tables for fast lookups. When you define the '__eq__()' method
    —which you encountered earlier—Python assumes that the object's value might change; for safety, it therefore sets '__hash__ = None'. 
    Consequently, if you attempt to use such an object as an element in a set or as a key in a dictionary, a 'TypeError: unhashable type' is raised.
"""

class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return (self.name, self.roll) == (other.name, other.roll)

    def __hash__(self):
        return hash((self.name, self.roll))

s1 = Student("rahim", 101)
s2 = Student("rahim", 101)

students = {s1, s2}
print(len(students))