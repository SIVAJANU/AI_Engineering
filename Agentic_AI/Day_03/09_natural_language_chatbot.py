# ==================================================
# UDAI - Natural Language Calculator Chatbot
# Day 03 - Exercise 09
# ==================================================

import re

# Import our existing calculator tools
import calculator_tools as tools


# ==================================================
# FUNCTION 1: Extract numbers from user input
# ==================================================

def extract_numbers(message):

    # Extract integers and decimal numbers
    matches = re.findall(r"-?\d+(?:\.\d+)?", message)

    numbers = []

    # Convert strings to float
    for value in matches:

        numbers.append(float(value))

    return numbers


# ==================================================
# FUNCTION 2: Identify user intent
# ==================================================

def identify_intent(message):

    if re.search(r"\b(add|sum|plus)\b", message):
        return "add"

    elif re.search(r"\b(subtract|minus)\b", message):
        return "subtract"

    elif re.search(r"\b(multiply|product|times)\b", message):
        return "multiply"

    elif re.search(r"\b(divide|division)\b", message):
        return "divide"

    elif re.search(r"\bsquare\b", message):
        return "square"

    elif re.search(r"\bcube\b", message):
        return "cube"

    elif re.search(r"\b(average|mean)\b", message):
        return "average"

    else:
        return "unknown"


# ==================================================
# MAIN PROGRAM
# ==================================================

print("=" * 55)
print("     UDAI NATURAL LANGUAGE ASSISTANT")
print("=" * 55)

print("Ask me a calculation question.")
print("Type 'help' for examples.")
print("Type 'bye' to exit.")

# Initialise counters
message_count = 0
tool_count = 0


# Continuous conversation
while True:

    # Receive the user's message
    message = input("\nYou: ").strip().lower()

    # Handle empty messages
    if message == "":
        print("Bot: Please enter a question.")
        continue

    # Check exit commands
    if message in ["bye", "exit", "quit"]:
        print("Bot: Goodbye!")
        break

    # Increment message counter
    message_count += 1

    # Handle greetings
    if message in ["hello", "hi", "hey"]:

        print("Bot: Hello! How can I help you?")
        continue

    # Display help menu
    if message == "help":

        print("\nTry these questions:")

        print("Add 100 and 200")
        print("Subtract 20 from 100")
        print("Multiply 10 by 5")
        print("Divide 100 by 4")
        print("What is the square of 12?")
        print("Find the cube of 5")
        print("Calculate average of 10 and 20")

        continue

    try:

        # Step 1: Identify user intent
        intent = identify_intent(message)

        # Step 2: Extract numbers
        numbers = extract_numbers(message)

        # Display internal processing
        print("\nDEBUG - Intent:", intent)
        print("DEBUG - Numbers:", numbers)

        # Step 3: Handle unknown requests
        if intent == "unknown":

            print("Bot: I could not identify the operation.")
            print("Bot: Type 'help' for examples.")

            continue

        # Step 4: Validate two-number operations
        if intent in ["add", "subtract", "multiply",
                      "divide", "average"]:

            if len(numbers) != 2:

                print("Bot: Please provide exactly two numbers.")
                continue

            a = numbers[0]
            b = numbers[1]

            # Execute addition tool
            if intent == "add":

                result = tools.add(a, b)

            # Execute subtraction tool
            elif intent == "subtract":

                # Example: subtract 20 from 100
                if re.search(r"\bfrom\b", message):

                    result = tools.subtract(b, a)

                else:

                    result = tools.subtract(a, b)

            # Execute multiplication tool
            elif intent == "multiply":

                result = tools.multiply(a, b)

            # Execute division tool
            elif intent == "divide":

                result = tools.divide(a, b)

            # Execute average tool
            elif intent == "average":

                result = tools.average(a, b)


        # Step 5: Validate single-number operations
        elif intent in ["square", "cube"]:

            if len(numbers) != 1:

                print("Bot: Please provide exactly one number.")
                continue

            number = numbers[0]

            # Execute square tool
            if intent == "square":

                result = tools.square(number)

            # Execute cube tool
            elif intent == "cube":

                result = tools.cube(number)


        # Step 6: Display the final result
        print("Bot: The result is", result)

        # Increment successful execution count
        tool_count += 1


    # Handle calculation errors
    except ValueError as error:

        print("Bot: Error:", error)

    except OverflowError:

        print("Bot: Number is too large.")


# ==================================================
# SESSION SUMMARY
# ==================================================

print("\n" + "=" * 50)

print("           SESSION SUMMARY")

print("=" * 50)

print("Total messages:", message_count)

print("Successful tool executions:", tool_count)

print("Thank you for using UDAI Assistant!")

print("=" * 50)