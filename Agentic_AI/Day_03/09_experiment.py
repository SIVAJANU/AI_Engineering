import re

message = "Please update my add to the list."

if re.search(r"\badd\b", message):
    print("Addition detected")
else:
    print("Addition not detected")