"""
1st key concept of oop
    - Inheritance: A mechanism that allows a class to inherit properties and methods from another class

    - The class that inherits is called the child class or derived class
    - The class from which the child class inherits is called the parent class or base class
"""

class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname

    def print_name(self):
        print(f"{self.firstname} {self.lastname}")


class Student(Person):
    def __init__(self, fname, lname):
        Person.__init__(self, fname, lname)

s = Student('Shadow', 'show')
s.print_name()