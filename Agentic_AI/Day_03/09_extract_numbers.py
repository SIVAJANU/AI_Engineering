# Import Python's regular expression module
import re

# Receive user input
message = input("Enter a sentence: ")

# Extract all positive digit sequences
numbers = re.findall(r"-?\d+(?:\.\d+)?", message)

# Display extracted numbers
print("Original message:", message)

print("Extracted numbers:", numbers)

# Display data type
print("Data type:", type(numbers))

# Count extracted numbers
print("Total numbers found:", len(numbers))