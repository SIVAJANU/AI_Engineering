# Get input from the user
message = input("Enter your message: ")

# Display original input
print("Original message:", message)

# Convert to lowercase
print("Lowercase:", message.lower())

# Convert to uppercase
print("Uppercase:", message.upper())

# Remove unwanted surrounding spaces
print("After strip:", message.strip())

# Combine both operations
print("Cleaned message:", message.strip().lower())