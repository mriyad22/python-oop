"""
1. Performing mathematical operations between two numbers using classes
"""
# class Calculator:
#     def __init__(self, a, b):
#         self.a = a
#         self.b = b
#
#     def add(self):
#         print(f'Addition: {self.a + self.b}')
#
#     def subtract(self):
#         print(f'Subtraction: {self.a - self.b}')
#
#     def multiply(self):
#         print(f'Multiplication: {self.a * self.b}')
#
#     def divide(self):
#         print(f'division: {self.a / self.b}')
#
# c1 = Calculator(8, 4)
#
# c1.add()
# c1.subtract()
# c1.multiply()
# c1.divide()




"""
2. Finding the roots of a quadratic equation using classes
"""
# import math
#
#
# class QuadraticEquation:
#     def __init__(self, a, b, c):
#         d = b*b - 4*a*c
#         if d < 0:
#             print('Roots are imaginary')
#         else:
#             x1 = (-b + math.sqrt(d)) / (2*a)
#             x2 = (-b - math.sqrt(d)) / (2*a)
#             print('X1 = %.2f'%x1, 'X2 = %.2f'%x2)
#             print('Roots are real')
#
# a = int(input('Enter a number A: '))
# b = int(input('Enter a number B: '))
# c = int(input('Enter a number C: '))
#
# q1 = QuadraticEquation(a, b, c)





"""
3. Calculating the area of a triangle using classes
"""
# import math
#
# class Triangle:
#     def __init__(self, a, b, c):
#         if (a + b) > c and (b + c) > a and (c + a) > b:
#             s = (a + b + c) / 2
#             area = math.sqrt(s * (s-a) * (s-b) * (s-c))
#             print(f'The area of the triangle is: {area:.2f}')
#         else:
#             print('Triangle cannot be made')
#
# a = float(input('Enter the first arm: '))
# b = float(input('Enter the second arm: '))
# c = float(input('Enter the third arm: '))
#
# t1 = Triangle(a, b, c)





"""
4. Finding the largest of three numbers using a class 
"""
# class FindMaxNum:
#     def __init__(self, num1, num2, num3):
#         if num1 > num2 and num1 > num3:
#             print(f'The largest number is {num1}')
#         elif num2 > num3 and num2 > num1:
#             print(f'The largest number is {num2}')
#         else:
#             print(f'The largest number is {num3}')
#
# a = float(input('Enter the first number: '))
# b = float(input('Enter the second number: '))
# c = float(input('Enter the third number: '))
#
# fmn = FindMaxNum(a, b, c)





"""
5. Calculating the area of a circle using class
"""
import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)

radius = float(input("Enter radius: "))

circle = Circle(radius)
print(circle.area())
