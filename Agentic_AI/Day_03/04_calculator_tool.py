# Addition tool
def add(a, b):
    return a + b


# Subtraction tool
def subtract(a, b):
    return a - b


# Multiplication tool
def multiply(a, b):
    return a * b


# Division tool
def divide(a, b):

    if b == 0:
        return "Cannot divide by zero."

    return a / b


# Test all calculator tools
print("Addition:", add(20, 10))

print("Subtraction:", subtract(20, 10))

print("Multiplication:", multiply(20, 10))

print("Division:", divide(20, 10))

print("Division error test:", divide(20, 0))