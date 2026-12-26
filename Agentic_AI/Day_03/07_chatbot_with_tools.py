# ==================================================
# UDAI - Chatbot with Python Tools
# Day 03 - Exercise 07
# ==================================================
#Currently, we are explicitly programming the tool selection rules. Later, an LLM will select tools based on natural-language requests.
# Import our reusable Python tools
import calculator_tools as tools


# Display welcome message
print("=" * 55)
print("         UDAI CHATBOT WITH TOOLS")
print("=" * 55)

print("Type 'help' to see available commands.")
print("Type 'bye' to exit.")


# Initialise counters
message_count = 0
tool_count = 0


# Start continuous conversation
while True:

    # Receive and clean user input
    message = input("\nYou: ").strip().lower()

    # Handle empty input
    if message == "":
        print("Bot: Please enter a message.")
        continue

    # Exit conversation
    if message in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Happy learning.")
        break

    # Count messages
    message_count += 1


    # ==========================================
    # GENERAL CONVERSATION
    # ==========================================

    if message in ["hello", "hi", "hey"]:

        print("Bot: Hello! How can I help you?")

    elif message == "who are you":

        print("Bot: I am your UDAI Tools Assistant.")

    elif message == "who created you":

        print("Bot: Siva created me using Python.")

    elif message == "what is ai":

        print("Bot: AI stands for Artificial Intelligence.")

    elif message == "what is python":

        print("Bot: Python is a programming language.")

    elif message == "what is agentic ai":

        print("Bot: Agentic AI can take actions to achieve goals.")


    # ==========================================
    # HELP MENU
    # ==========================================

    elif message == "help":

        print("\nAvailable Commands:")
        print("-" * 35)

        print("hello")
        print("who are you")
        print("who created you")
        print("what is ai")
        print("what is python")
        print("what is agentic ai")

        print("\nAvailable Calculator Tools:")

        print("add")
        print("subtract")
        print("multiply")
        print("divide")
        print("square")
        print("cube")
        print("percentage")
        print("average")
        print("even or odd")
        print("temperature")

        print("\nOther Commands:")

        print("status")
        print("bye")


    # ==========================================
    # SESSION STATUS
    # ==========================================

    elif message == "status":

        print("Messages received:", message_count)
        print("Tools executed:", tool_count)


    # ==========================================
    # TOOL EXECUTION
    # ==========================================

    else:

        try:

            # Addition tool
            if message == "add":

                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                result = tools.add(a, b)


            # Subtraction tool
            elif message == "subtract":

                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                result = tools.subtract(a, b)


            # Multiplication tool
            elif message == "multiply":

                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                result = tools.multiply(a, b)


            # Division tool
            elif message == "divide":

                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                result = tools.divide(a, b)


            # Square tool
            elif message == "square":

                number = float(input("Enter a number: "))

                result = tools.square(number)


            # Cube tool
            elif message == "cube":

                number = float(input("Enter a number: "))

                result = tools.cube(number)


            # Percentage tool
            elif message == "percentage":

                obtained = float(input("Enter obtained marks: "))
                total = float(input("Enter total marks: "))

                result = tools.percentage(obtained, total)


            # Average tool
            elif message == "average":

                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                result = tools.average(a, b)


            # Even or Odd tool
            elif message == "even or odd":

                number = int(input("Enter an integer: "))

                result = tools.check_even_odd(number)


            # Temperature conversion tool
            elif message == "temperature":

                celsius = float(input("Enter Celsius: "))

                result = tools.celsius_to_fahrenheit(celsius)


            # Unknown request
            else:

                print("Bot: Sorry, I don't understand.")
                print("Bot: Type 'help' for available commands.")

                continue


            # Display the tool result
            print("Bot: Result:", result)

            # Count successful tool executions
            tool_count += 1


        # Handle invalid input
        except ValueError as error:

            print("Bot: Error:", error)

        except OverflowError:

            print("Bot: Number is too large.")


# ==========================================
# SESSION SUMMARY
# ==========================================

print("\n" + "=" * 50)

print("           CHAT SESSION SUMMARY")

print("=" * 50)

print("Total messages received:", message_count)

print("Total successful tool executions:", tool_count)

print("Thank you for using UDAI Assistant!")

print("=" * 50)