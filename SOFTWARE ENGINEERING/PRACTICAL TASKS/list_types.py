# Create a list variable to store the names of three friends
friends_names = ["John Smith", "Jane Doe", "Michael Johnson"]

# Print the name of the first friend
print(friends_names[0])

# Print the name of the last friend
print(friends_names[-1])

# Print the length of the list
print(len(friends_names))

# Define a list of ages corresponding to each friend
friends_ages = [25, 28, 32]

# Print each friend's name and age in a sentence
for i in range(len(friends_names)):
    print(f"{friends_names[i]} is {friends_ages[i]} years old")

# Allow the user to exit the program gracefully
input("Press Enter to exit...")
