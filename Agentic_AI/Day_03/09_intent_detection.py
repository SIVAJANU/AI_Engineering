import re

# Receive and clean user input
message = input("You: ").strip().lower()

# Extract numbers
numbers = re.findall(r"-?\d+(?:\.\d+)?", message)

# Identify user intent using keyword matching
if re.search(r"\b(add|sum|plus)\b", message):

    intent = "addition"

elif re.search(r"\b(subtract|minus)\b", message):

    intent = "subtraction"

elif re.search(r"\b(multiply|product|times)\b", message):

    intent = "multiplication"

elif re.search(r"\b(divide|division)\b", message):

    intent = "division"

elif re.search(r"\bsquare\b", message):

    intent = "square"

elif re.search(r"\bcube\b", message):

    intent = "cube"

elif re.search(r"\b(average|mean)\b", message):

    intent = "average"

else:

    intent = "unknown"


# Display identified information
print("\nUser message:", message)

print("Identified intent:", intent)

print("Extracted numbers:", numbers)