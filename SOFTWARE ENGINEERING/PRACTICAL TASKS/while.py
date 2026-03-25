# Number Validator with Exit Condition
# This program asks the user to enter numbers until -1 is entered
# Validates that numbers are greater than 0

numbers = []
user_input = ""

# While loop that keeps running as long as the user has not entered -1
while user_input != "-1":
    user_input = input("Enter a number (or -1 to quit): ")
    
    # Skip validation if user wants to exit
    if user_input == "-1":
        break
    
    # Try to convert to integer
    try:
        number = int(user_input)
        
        # Validate that the number is greater than 0
        if number > 0 or number != -1:
            # Add the number into the numbers array
            numbers.append(number)
            print(f"Number {number} added successfully.")
        else:
            # Delete the number from memory (set to None)
            number = None
            print("Error: Number must be greater than 0. Please try again.")
    except ValueError:
        print("Error: Please enter a valid integer.")

# Display all valid numbers entered
print(f"\nYou entered {len(numbers)} valid number(s): {numbers}")

# Calculate and display average
if numbers:
    average = sum(numbers) / len(numbers)
    print(f"Average of all numbers: {average}")
else:
    print("No numbers were entered to calculate average.")

# Allow user to gracefully exit
input("\nPress Enter to exit...")
