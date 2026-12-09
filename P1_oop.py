"""
1. What is OOP?
    - OOP stands for Object-Oriented Programming.
    - It is a programming paradigm that organizes code into objects, which are instances of classes.
    - Each object has its own state and behavior, and objects can interact with each other to perform tasks.


2. Advantages of OOP
    - Modularity: Code is organized into classes and objects, making it easier to manage and maintain.
    - Reusability: Classes can be reused in different parts of the program or in different programs.
    - Encapsulation: Data and methods are bundled together, protecting the internal state of objects from external interference.


3.What are Classes and Objects?
    - A class is a blueprint for creating objects. It defines the properties and methods that the objects will have.
    - An object is an instance of a class. It has its own state and behavior, which are defined by the class.

        Class   	Objects
        ------      --------
        Fruit  -->	Apple, Banana, Mango
        Car    -->	Volvo, Audi, Toyota


4. key Concepts of OOP
    - Inheritance: A mechanism that allows a class to inherit properties and methods from another class
    - Polymorphism: The ability of an object to take on many forms. This allows a single interface to be used to represent different types of objects.
    - Abstraction: The process of hiding complex implementation details and showing only the essential features of an object.
    - Encapsulation: The practice of keeping an object's state private and providing public methods to access and modify that state.
"""


"""
--------------------CONTEXT-----------------------
5. What is the __init__() Method?
6. Why Use __init__() method?
7. With __init__(), you can set initial values when creating the object
8. Default Values in __init__()
9. Multiple Parameters
10. The self Parameter
11. Why Use self?
12. Calling Methods with self-
13. Class Properties
14. Modifying Object Properties
15. Deleting Object Properties
16. Class Properties vs Object Properties
17. Modifying Class Properties
18. Add New Properties
19. Methods with Parameters
20. Class Methods
21. Methods Accessing Properties
22. Methods Modifying Properties
23. The __str__() Method
24. Multiple Methods
25. Delete Methods
"""

class MyClass:
    x = 5

obj1 = MyClass()
obj2 = MyClass()
obj3 = MyClass()

print(obj1.x)
print(obj2.x)
print(obj3.x)




"""
5. What is the __init__() Method?
    - The __init__() method is a special method in Python classes. 
    - It is called when an object is created from a class and allows the class to initialize the attributes of the object.
    
    
    All classes have a built-in method called __init__(), which is always executed when the class is being initiated.
    The __init__() method is used to assign values to object properties, or to perform operations that are necessary when the object is being created.

    Note: The __init__() method is called automatically every time the class is being used to create a new object.
"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("Shadow", 23)

print(p1.name)
print(p1.age)





"""
6. Why Use __init__() method?
    Without the __init__() method, you would need to set properties manually for each object.
"""

class Person:
    pass

p1 = Person()
p1.name = "shadow"
p1.age = 32

print(p1.name)
print(p1.age)





"""
7. With __init__(), you can set initial values when creating the object
"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("John", 25)
print(f"Mein name ist {p1.name} und Ich bin {p1.age} jahre alt")






"""
8. Default Values in __init__()
    We can also set default values for parameters in the __init__() method:
"""

class Person:
    def __init__(self, name, age=32):
        self.name = name
        self.age = age

p1 = Person("shadow")
p2 = Person('Shadow', 23)

print(p1.name, p1.age)
print(p2.name, p2.age)





"""
9. Multiple Parameters
    The __init__() method can have as many parameters as you need:
"""

class Person:
    def __init__(self, name, roll, age, address):
        self.name = name
        self.roll = roll
        self.age = age
        self.address = address
        self.email = ""

p1 = Person('Shadow', 101, 23, 'berlin')
print(p1.name)
print(p1.roll)
print(p1.age)
print(p1.address)





"""
10. The self Parameter
    The self parameter is a reference to the current instance of the class. It is used to access properties and methods that belong to the class.
    
    NOTE: The self parameter must be the first parameter of any method in the class.
    
11. Why Use self?
    Without self, Python would not know which object's properties you want to access:
    
    The self parameter links the method to the specific object:
"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f'Hello {self.name}!')

p1 = Person('Shadow', 23)
p1.greet()






"""
Self does not have to be named self, you can call it whatever you like, 
but it has to be the first parameter of any method in the class.
"""

class Person:
    def __init__(myobj, name, age):
        myobj.name = name
        myobj.age = age

    def greet(self):
        print("Hello, my name is " + self.name)

p1 = Person("John", 25)
p1.greet()






"""
12. Calling Methods with self-
    You can also call other methods within the class using self:  Call one method from another method using self.
"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f'Hello {self.name}!'

    def welcome(self):
        message = self.greet()
        print(message + "Welcome to this state")

p1 = Person('Shadow', 23)
p1.welcome()






"""
13. Class Properties
    Properties are variables that belong to a class. They store data for each object created from the class.
    
    You can access object properties using dot notation:-
"""

class Car:
    def __init__(self, make, model, year):
        self.make = make  #--> It's a properties
        self.model = model  #--> Another properties
        self.year = year #--> Another properties too

p1 = Car("Toyota", "Camry", 2020)
print(p1.make)
print(p1.model)
print(p1.year)





"""
14. Modifying Object Properties
    You can modify properties on objects like this:
"""

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

p1 = Car("Toyota", "Camry", 2020)
print(p1.make)
p1.make = "Honda"
print(p1.make)




"""
15. Deleting Object Properties
    You can delete properties on objects by using the del keyword:
    del object_name.property_name
"""

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year


p1 = Car("Toyota", "Camry", 2020)
print(p1.make)
del p1.make
print(p1.make)  # This will raise an AttributeError






"""
16. Class Properties vs Object Properties
    Properties defined inside __init__() belong to each object (instance properties).
    Properties defined outside methods belong to the class itself (class properties) and are shared by all objects.
"""

class Person:
    species = 'human'   #--> Class properties

    def __init__(self, name):
        self.name = name    #--> Instance properties

p1 = Person('Shadow')
p2 = Person('Tom')

print(f"name: {p1.name}, species: {p1.species}")
print(f'name: {p2.name}, species: {p2.species}')





"""
17. Modifying Class Properties
    When you modify a class property, it affects all objects.
"""

class Person:
    species = 'human'

    def __init__(self, name):
        self.name = name

p1 = Person('Shadow')
p2 = Person('Tom')

Person.species = 'animal'
print(f'Name: {p1.name}, species: {p1.species}')
print(f'Name: {p2.name}, species: {p2.species}')






"""
18. Add New Properties
    can be added new properties to existing objects.
"""

class Person:
    def __init__(self, name):
        self.name = name


p1 = Person('Shadow')
p1.age = 23
p1.address = 'London'

print(f"Name: {p1.name}, Age: {p1.age}, Address: {p1.address}")






"""
19. Class Methods
    Methods are functions that belong to a class. They define the behavior of objects created from the class.
"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):    #--> class method
        print(f'Hello, my name is {self.name} and I am {self.age} years old.')

p1 = Person('Shadow', 23)
p1.greet()





"""
20. Methods with Parameters
    Methods can accept parameters just like regular functions.
"""


class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b != 0:
            return a / b
        else:
            return "Cannot divide by zero"

c1 = Calculator()
print(c1.add(1, 2))
print(c1.subtract(5, 3))
print(c1.multiply(4, 6))
print(c1.divide(10, 2))






"""
21. Methods Accessing Properties
    Methods can access and modify object properties using 'self'.
"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_info(self):
        return f'{self.name} is {self.age} years old'

p1 = Person('Shadow', 23)
print(p1.get_info())






"""
22. Methods Modifying Properties
    Methods can modify the properties of an object:
"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def celebrate_birthday(self):
        self.age += 1
        return f'happy birthday! you are now {self.age} years old'

p1 = Person('Shadow', 23)
print(p1.celebrate_birthday())
print(p1.celebrate_birthday())






"""
23. The __str__() Method
    The __str__() method is a special method in Python classes that is called when you use the str() function or print an object. 
    It allows you to define a human-readable string representation of the object.
    
    without and with __str__() method
"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person('shadow', 23)
print(p1)




class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f'{self.name}, ({self.age})'

p1 = Person('Shadow', 23)
print(p1)





"""
24. Multiple Methods
    A class can have multiple methods that work together to provide a complete set of functionality.
"""

class MusicPlaylist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)
        print(f"Added song: '{song}'")

    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)
            print(f"Removed song: '{song}'")
        else:
            print(f"Removed song: not found")

    def show_songs(self):
        print(f'Music "{self.name}":')
        for song in self.songs:
            print(f'    -{song}')


playlist = MusicPlaylist("Favorites")
playlist.add_song('Unstoppable')
playlist.add_song('Diamond')
playlist.remove_song('Unstoppable')
playlist.show_songs()





"""
25. Delete Methods
    You can delete methods from a class using the del keyword:
"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f'Hello {self.name}!')


p1 = Person('Tom', 23)

del p1.greet

p1.greet()  # This will cause an AttributeError
