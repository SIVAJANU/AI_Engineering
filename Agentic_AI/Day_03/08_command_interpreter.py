# ===============================================
# UDAI - Simple Command Interpreter
# Day 03 - Exercise 08
# ===============================================

# Import our existing calculator functions
import calculator_tools as tools


# Welcome message
print("=" * 50)
print("       UDAI COMMAND ASSISTANT")
print("=" * 50)

print("Example commands:")
print("add 10 20")
print("subtract 100 50")
print("multiply 5 10")
print("divide 100 4")
print("square 5")
print("cube 3")
print("Type 'exit' to close.")


# Start continuous conversation
while True:

    # Step 1: Receive user input
    message = input("\nYou: ").strip().lower()

    # Step 2: Handle empty input
    if message == "":
        print("Bot: Please enter a command.")
        continue

    # Step 3: Check exit commands
    if message in ["bye", "exit", "quit"]:
        print("Bot: Goodbye!")
        break

    # Step 4: Split the message
    words = message.split()

    # Step 5: Extract the operation
    operation = words[0]

    # Display internal processing for learning
    print("DEBUG - Split words:", words)
    print("DEBUG - Operation:", operation)
    print("DEBUG - Element count:", len(words))

    try:

        # Tools requiring two numbers
        if operation in ["add", "subtract", "multiply", "divide"]:

            # Validate number of elements
            if len(words) != 3:
                print("Bot: Please provide two numbers.")
                print("Example: add 10 20")
                continue

            # Convert strings into numbers
            a = float(words[1])
            b = float(words[2])

            # Select the appropriate tool
            if operation == "add":
                result = tools.add(a, b)

            elif operation == "subtract":
                result = tools.subtract(a, b)

            elif operation == "multiply":
                result = tools.multiply(a, b)

            elif operation == "divide":
                result = tools.divide(a, b)


        # Tools requiring one number
        elif operation in ["square", "cube"]:

            # Validate number of elements
            if len(words) != 2:
                print("Bot: Please provide one number.")
                print("Example: square 5")
                continue

            # Convert string into a number
            number = float(words[1])

            # Select the appropriate tool
            if operation == "square":
                result = tools.square(number)

            elif operation == "cube":
                result = tools.cube(number)


        # Handle unknown operations
        else:
            print("Bot: Unknown command.")
            continue


        # Display successful result
        print("Bot: Result:", result)


    # Handle invalid numeric inputs
    except ValueError as error:

        print("Bot: Error:", error)

    except OverflowError:

        print("Bot: Number is too large.")


# End of program
print("Thank you for using UDAI Command Assistant!")