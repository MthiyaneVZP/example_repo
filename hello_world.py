# Hello World Program with User Input
# ======================================
# This program takes the user's name and age as input,
# prints "Hello World!", and then displays the user's name and age.

# PSEUDOCODE:
# -----------
# BEGIN
#     # Prompt user for their name
#     DISPLAY "Please enter your name: "
#     READ user_name
#
#     # Prompt user for their age
#     DISPLAY "Please enter your age: "
#     READ user_age
#
#     # Output the required messages
#     DISPLAY "Hello World!"
#     DISPLAY "Name: " + user_name + " Age: " + user_age
# END

# Actual Python implementation:
# ----------------------------

# Get user input for name
user_name = input("Please enter your name: ")

# Get user input for age
user_age = input("Please enter your age: ")

# Print "Hello World!"
print("Hello World!")

# Print user's name and age on the same line
print("Name:", user_name, "Age:", user_age)

# Pause to allow user to view the message before exiting
input("Press Enter to exit...")
