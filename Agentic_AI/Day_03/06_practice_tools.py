# ==================================================
# UDAI - AI Engineering
# Day 03 - Exercise 06
# Building reusable Python tools
# ==================================================


# TOOL 1: Calculate square
def square(number):
    return number ** 2


# TOOL 2: Calculate cube
def cube(number):
    return number ** 3


# TOOL 3: Calculate percentage
def percentage(obtained, total):

    # Prevent division by zero
    if total == 0:
        return "Total cannot be zero."

    return (obtained / total) * 100


# TOOL 4: Calculate average
def average(a, b):
    return (a + b) / 2


# TOOL 5: Check even or odd
def check_even_odd(number):

    if number % 2 == 0:
        return "Even"

    else:
        return "Odd"


# TOOL 6: Convert Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# ==================================================
# MAIN PROGRAM
# ==================================================

print("=" * 50)
print("        UDAI PYTHON TOOLS ASSISTANT")
print("=" * 50)

# Initialise tool execution counter
tool_count = 0

# Start continuous execution
while True:

    # Display available tools
    print("\nAvailable Tools:")
    print("-" * 35)

    print("1. Square")
    print("2. Cube")
    print("3. Percentage")
    print("4. Average")
    print("5. Even or Odd")
    print("6. Celsius to Fahrenheit")
    print("7. Exit")

    print("-" * 35)

    # Receive user choice
    choice = input("Select a tool (1-7): ").strip()

    # Exit the application
    if choice == "7":
        print("\nClosing tools assistant...")
        break

    # Validate user selection
    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Invalid selection. Please try again.")
        continue

    # Handle invalid numeric inputs
    try:

        # Execute Square Tool
        if choice == "1":

            number = float(input("Enter a number: "))

            result = square(number)

            print("Square:", result)


        # Execute Cube Tool
        elif choice == "2":

            number = float(input("Enter a number: "))

            result = cube(number)

            print("Cube:", result)


        # Execute Percentage Tool
        elif choice == "3":

            obtained = float(input("Enter obtained marks: "))

            total = float(input("Enter total marks: "))

            result = percentage(obtained, total)

            if total == 0:
                print(result)
                continue

            print("Percentage:", result, "%")


        # Execute Average Tool
        elif choice == "4":

            a = float(input("Enter first number: "))

            b = float(input("Enter second number: "))

            result = average(a, b)

            print("Average:", result)


        # Execute Even or Odd Tool
        elif choice == "5":

            number = int(input("Enter an integer: "))

            result = check_even_odd(number)

            print("The number is:", result)


        # Execute Temperature Conversion Tool
        elif choice == "6":

            celsius = float(input("Enter temperature in Celsius: "))

            result = celsius_to_fahrenheit(celsius)

            print("Temperature in Fahrenheit:", result)


        # Count successful tool executions
        tool_count += 1


    # Handle incorrect numeric input
    except ValueError:

        print("Error: Please enter a valid numeric value.")

        continue


# ==================================================
# SESSION SUMMARY
# ==================================================

print("\n" + "=" * 50)

print("           TOOL EXECUTION SUMMARY")

print("=" * 50)

print("Total successful tool executions:", tool_count)

print("Thank you for using UDAI Tools Assistant!")

print("=" * 50)