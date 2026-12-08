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
import math


class QuadraticEquation:
    def __init__(self, a, b, c):
        d = b*b - 4*a*c
        if d < 0:
            print('Roots are imaginary')
        else:
            x1 = (-b + math.sqrt(d)) / (2*a)
            x2 = (-b - math.sqrt(d)) / (2*a)
            print('X1 = %.2f'%x1, 'X2 = %.2f'%x2)
            print('Roots are real')

a = int(input('Enter a number A: '))
b = int(input('Enter a number B: '))
c = int(input('Enter a number C: '))

q1 = QuadraticEquation(a, b, c)