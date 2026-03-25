# Program to collect incorrect names until "John" is entered

# Create an empty list to store incorrect names
incorrect_names = []

# Get user input
name = input("Enter a name: ")

# While the name is not "John", add it to the list
while name != "John":
    if name.lower() == "quit":
        break
    incorrect_names.append(name)
    name = input("Enter a name: ")

# Print the list of incorrect names
print("Incorrect names:", incorrect_names)
