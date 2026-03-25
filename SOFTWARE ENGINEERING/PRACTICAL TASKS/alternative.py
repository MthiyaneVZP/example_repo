# Alternative Case Program
# This program makes each alternate character uppercase and each other alternate character lowercase

# Get input from the user
user_input = input("Enter a string: ")

# Create the result string with alternating case
result = ""
for i in range(len(user_input)):
    if i % 2 == 0:
        # Even index (0, 2, 4, ...) - uppercase
        result += user_input[i].upper()
    else:
        # Odd index (1, 3, 5, ...) - lowercase
        result += user_input[i].lower()

# Display the result
print("Result:", result)

# Allow user to exit gracefully
input("Press Enter to exit...")
