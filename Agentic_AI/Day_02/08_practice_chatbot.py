# ==========================================
# UDAI - AI Engineering Practice Chatbot
# Day 02 - Exercise 08
# ==========================================

# Display welcome message
print("=" * 50)
print("       Welcome to UDAI AI Assistant")
print("=" * 50)

print("Type 'help' to see available questions.")
print("Type 'bye', 'exit' or 'quit' to close.")

# Initialise the message counter
message_count = 0

# Start continuous conversation
while True:

    # Receive user input
    message = input("\nYou: ")

    # Remove unwanted spaces and convert to lowercase
    message = message.strip().lower()

    # Check for empty input
    if message == "":
        print("Bot: Please enter a valid message.")
        continue

    # Check for exit commands
    if message in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Happy learning.")
        break

    # Count valid non-exit messages
    message_count += 1

    # Handle greetings
    if message in ["hello", "hi", "hey"]:
        print("Bot: Hello! How can I help you?")

    elif message == "good morning":
        print("Bot: Good morning! Have a wonderful day.")

    elif message == "good afternoon":
        print("Bot: Good afternoon! Hope you are doing well.")

    elif message == "good evening":
        print("Bot: Good evening! Let's learn something new.")

    # Assistant introduction
    elif message == "who are you":
        print("Bot: I am your UDAI learning assistant.")

    elif message == "who created you":
        print("Bot: Siva created me using Python.")

    # AI-related questions
    elif message == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif message == "what is agentic ai":
        print("Bot: Agentic AI can take actions to achieve goals.")

    elif message == "what is llm":
        print("Bot: LLM stands for Large Language Model.")

    # Programming-related questions
    elif message == "what is python":
        print("Bot: Python is a programming language.")

    elif message == "what is sql":
        print("Bot: SQL stands for Structured Query Language.")

    # Cloud-related questions
    elif message == "what is gcp":
        print("Bot: GCP stands for Google Cloud Platform.")

    elif message == "what is bigquery":
        print("Bot: BigQuery is Google's serverless data warehouse.")

    # Display available questions
    elif message == "help":

        print("\nBot: You can ask me the following questions:")

        print("-" * 40)
        print("1. Hello")
        print("2. Good morning")
        print("3. Good afternoon")
        print("4. Good evening")
        print("5. Who are you")
        print("6. Who created you")
        print("7. What is AI")
        print("8. What is Agentic AI")
        print("9. What is LLM")
        print("10. What is Python")
        print("11. What is SQL")
        print("12. What is GCP")
        print("13. What is BigQuery")
        print("14. Count")
        print("15. Bye / Exit / Quit")
        print("-" * 40)

    # Display current message count
    elif message == "count":
        print("Bot: Total messages received:", message_count)

    # Handle unknown questions
    else:
        print("Bot: Sorry, I don't understand.")
        print("Bot: Type 'help' to see available questions.")


# Execute after exiting the while loop
print("\n" + "=" * 50)
print("            CHAT SESSION SUMMARY")
print("=" * 50)

print("Total messages received:", message_count)

print("Thank you for using UDAI AI Assistant!")

print("=" * 50)