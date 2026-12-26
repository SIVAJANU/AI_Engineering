# Receive command from user
message = input("Enter command: ").strip().lower()

# Split the command
words = message.split()

# Display the complete list
print("Complete list:", words)

# Check whether exactly three elements exist
if len(words) == 3:

    operation = words[0]

    number1 = words[1]

    number2 = words[2]

    # Display individual elements
    print("Operation:", operation)

    print("First number:", number1)

    print("Second number:", number2)

    # Check data types
    print("Operation type:", type(operation))

    print("First number type:", type(number1))

    print("Second number type:", type(number2))

else:

    print("Please enter a command like: add 10 20")