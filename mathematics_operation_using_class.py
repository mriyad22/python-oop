"""
1. Performing mathematical operations between two numbers using classes
"""
class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        print(f'Addition: {self.a + self.b}')

    def subtract(self):
        print(f'Subtraction: {self.a - self.b}')

    def multiply(self):
        print(f'Multiplication: {self.a * self.b}')

    def divide(self):
        print(f'division: {self.a / self.b}')

c1 = Calculator(8, 4)

c1.add()
c1.subtract()
c1.multiply()
c1.divide()