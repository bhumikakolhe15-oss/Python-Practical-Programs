# Unit 2 - Q1: Functions and Function Arguments

def add(a, b, operation="addition"):
    return a + b

def subtract(a, b, operation="subtraction"):
    return a - b

def multiply(a, b, operation="multiplication"):
    return a * b

def divide(a, b, operation="division"):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Positional arguments
print("\nUsing positional arguments:")
print("Addition:", add(num1, num2))
print("Subtraction:", subtract(num1, num2))
print("Multiplication:", multiply(num1, num2))
print("Division:", divide(num1, num2))

# Keyword arguments and default arguments
print("\nUsing keyword arguments:")
print("Addition:", add(a=num1, b=num2, operation="add"))
print("Default operation example:", add(num1, num2))
