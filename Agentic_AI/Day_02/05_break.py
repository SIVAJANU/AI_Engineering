# Start a continuous loop
while True:

    # Receive user input
    message = input("You: ")

    # Clean the message
    message = message.strip().lower()

    # Check whether the user wants to exit
    if message == "bye":
        print("Bot: Goodbye!")
        break

    # Display the message
    print("Bot: You entered", message)

# Execute after exiting the loop
print("Chat session closed.")