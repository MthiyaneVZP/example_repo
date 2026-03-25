# This program collects personal details from the user including name, age, house number, and street name

# Prompt the user to enter their name and store it in a variable
name = input("Enter your name: ")

# Prompt the user to enter their age and convert it to an integer for numerical operations
age = int(input("Enter your age: "))

# Prompt the user to enter their house number and convert it to an integer
house_number = int(input("Enter your house number: "))

# Prompt the user to enter their street name and store it in a variable
street_name = input("Enter your street name: ")

# Display the collected information in the specified format
print(f"This is {name}. They are {age} years old and lives at house number {house_number} on {street_name} street.")

# Wait for the user to press Enter before closing the program
input("Press Enter to exit...")
