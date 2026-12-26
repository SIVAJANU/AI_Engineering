# Receive a message from the user
message = input("Welcome...Say Something: ")

# Check what the user entered
if message == "hello":
    print("Bot: Hello! How can I help you?")

elif message == "bye":
    print("Bot: Goodbye! Have a nice day.")

else:
    print("Bot: Sorry, I don't understand.")