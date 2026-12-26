# ==========================================
# UDAI - Understanding split()
# ==========================================

# Receive user input
message = input("Enter your command: ")

# Clean the input
message = message.strip().lower()

# Split the message into individual words
words = message.split()

# Display the original cleaned message
print("Cleaned message:", message)

# Display the list
print("Split message:", words)

# Display the data type
print("Data type:", type(words))

# Count the number of elements
print("Number of elements:", len(words))