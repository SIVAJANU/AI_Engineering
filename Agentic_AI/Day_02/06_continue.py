while True:

    message = input("You: ").strip().lower()

    # Check whether the input is empty
    if message == "":
        print("Bot: Please enter a valid message.")
        continue

    # Check whether the user wants to exit
    if message == "bye":
        print("Bot: Goodbye!")
        break

    # Process valid messages
    print("Bot: Received your message:", message)