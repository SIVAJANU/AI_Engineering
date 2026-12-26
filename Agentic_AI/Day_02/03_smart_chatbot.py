# Welcome message
print("Welcome to UDAI Assistant!")

# Receive user input
message = input("You: ")

# Clean the user input
message = message.strip().lower()

# Check conditions
if message == "hello":
    print("Bot: Hello! How can I help you?")

elif message == "hi":
    print("Bot: Hi! Welcome to UDAI.")

elif message == "who are you":
    print("Bot: I am your UDAI learning assistant.")

elif message == "what is ai":
    print("Bot: AI stands for Artificial Intelligence.")

elif message == "Who created you":
    print("Bot: I was created by a Siva team of developers.")

elif message == "what is sql":
    print("Bot: SQL stands for Structured Query Language.")

elif message == "what is agentic ai":
    print("Bot: Agentic AI refers to artificial intelligence systems that can perform tasks autonomously.")

elif message == "bye":
    print("Bot: Goodbye! Happy learning.")

elif message == "":
    print("Bot: Please enter a message.")

else:
    print("Bot: Sorry, I don't understand.")