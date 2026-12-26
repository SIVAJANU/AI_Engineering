# ============================================
# UDAI - Reusable Calculator Tools
# ============================================


# Tool 1: Addition
def add(a, b):
    return a + b


# Tool 2: Subtraction
def subtract(a, b):
    return a - b


# Tool 3: Multiplication
def multiply(a, b):
    return a * b


# Tool 4: Division
def divide(a, b):

    if b == 0:
        raise ValueError("Cannot divide by zero.")

    return a / b


# Tool 5: Square
def square(number):
    return number ** 2


# Tool 6: Cube
def cube(number):
    return number ** 3


# Tool 7: Percentage
def percentage(obtained, total):

    if total == 0:
        raise ValueError("Total cannot be zero.")

    return (obtained / total) * 100


# Tool 8: Average
def average(a, b):
    return (a + b) / 2


# Tool 9: Even or Odd
def check_even_odd(number):

    if number % 2 == 0:
        return "Even"

    return "Odd"


# Tool 10: Temperature conversion
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32