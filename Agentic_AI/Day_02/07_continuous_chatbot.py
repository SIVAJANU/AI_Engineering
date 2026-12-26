# Welcome message
print("=" * 45)
print("       UDAI AI Learning Assistant")
print("=" * 45)

print("Type 'bye' to exit the conversation.")

# Start the conversation
while True:

    # Accept and clean user input
    message = input("\nYou: ").strip().lower()

    # Handle empty messages
    if message == "":
        print("Bot: Please enter a message.")
        continue

    # Exit the conversation
    if message == "bye":
        print("Bot: Goodbye! Happy learning.")
        break

    # Respond to greetings
    elif message == "hello":
        print("Bot: Hello! How can I help you?")

    elif message == "hi":
        print("Bot: Hi! Welcome to UDAI.")

    # Answer basic questions
    elif message == "who are you":
        print("Bot: I am your UDAI learning assistant.")

    elif message == "who created you":
        print("Bot: Siva created me using Python.")

    elif message == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif message == "what is sql":
        print("Bot: SQL stands for Structured Query Language.")

    elif message == "what is python":
        print("Bot: Python is a programming language.")

    elif message == "what is agentic ai":
        print("Bot: Agentic AI can take actions to achieve goals.")

    # Handle unknown questions
    else:
        print("Bot: Sorry, I don't understand.")

# End of the conversation
print("\nThank you for using UDAI Assistant!")