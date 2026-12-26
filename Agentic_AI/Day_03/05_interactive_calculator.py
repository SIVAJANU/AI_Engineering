# Define calculator functions

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):

    if b == 0:
        return "Cannot divide by zero."

    return a / b


# Welcome message
print("=" * 45)
print("       UDAI Calculator Tool")
print("=" * 45)

# Start continuous execution
while True:

    print("\nAvailable operations:")
    print("add")
    print("subtract")
    print("multiply")
    print("divide")
    print("exit")

    # Get operation from user
    operation = input("\nEnter operation: ").strip().lower()

    # Exit calculator
    if operation == "exit":
        print("Thank you for using UDAI Calculator!")
        break

    # Validate operation
    if operation not in ["add", "subtract", "multiply", "divide"]:
        print("Invalid operation. Please try again.")
        continue

    # Accept numeric inputs
    try:
        number1 = float(input("Enter first number: "))
        number2 = float(input("Enter second number: "))

    except ValueError:
        print("Please enter valid numbers.")
        continue

    # Select the appropriate tool
    if operation == "add":
        result = add(number1, number2)

    elif operation == "subtract":
        result = subtract(number1, number2)

    elif operation == "multiply":
        result = multiply(number1, number2)

    elif operation == "divide":
        result = divide(number1, number2)

    # Display result
    print("Result:", result)