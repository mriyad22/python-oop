"""
1st key concept of oop
    - Inheritance: A mechanism that allows a class to inherit properties and methods from another class

    - The class that inherits is called the child class or derived class
    - The class from which the child class inherits is called the parent class or base class
"""

# class Person:
#     def __init__(self, fname, lname):
#         self.firstname = fname
#         self.lastname = lname
#
#     def print_name(self):
#         print(f"{self.firstname} {self.lastname}")
#
#
# class Student(Person):
#     def __init__(self, fname, lname):
#         Person.__init__(self, fname, lname)
#
# s = Student('Shadow', 'show')
# s.print_name()





"""
3. super() Function
     super() function will make the child class inherit all the methods and properties from its parent.
     
     By using the super() function, you do not have to use the name of the parent element, 
     it will automatically inherit the methods and properties from its parent.
"""
#--> parent class
# class Person:
#     def __init__(self, fname, lname):
#         self.firstname = fname
#         self.lastname = lname
#
#     def print_firstname(self):
#         print(f'name: {self.firstname} {self.lastname}')
#
#
#
# #--> child class
# class Student(Person):
#     def __init__(self, fname, lname):
#         super().__init__(fname, lname)
#
# s1 = Student('shadow', 'show')
# s1.print_firstname()






"""
4. Add Properties
    Add a property called graduationyear to the Student (child class)
"""
#--> parent class
# class Person:
#     def __init__(self, fname, lname):
#         self.firstname = fname
#         self.lastname = lname
#
#     def print_firstname(self):
#         print(f'name: {self.firstname} {self.lastname}')
#
#
#
# #--> child class
# class Student(Person):
#     def __init__(self, fname, lname, year):
#         super().__init__(fname, lname)
#         self.graduationyear = year
#
# s1 = Student('shadow', 'show', 2027)
# s1.print_firstname()
# print(f'Graduation Year: {s1.graduationyear}')










"""
5. Add Methods
    Add a method called welcome to the Student class.
    
    
NOTE: If you add a method in the child class with the same name as a function in the parent class, 
      the inheritance of the parent method will be overridden.
"""

class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname

    def print_firstname(self):
        print(f'name: {self.firstname} {self.lastname}')



#--> child class
class Student(Person):
    def __init__(self, fname, lname, year):
        super().__init__(fname, lname)
        self.graduationyear = year

    def welcome(self):
        print(f"Welcome {self.firstname} {self.lastname} to the class of {self.graduationyear}")

s1 = Student('shadow', 'show', 2027)
s1.welcome()