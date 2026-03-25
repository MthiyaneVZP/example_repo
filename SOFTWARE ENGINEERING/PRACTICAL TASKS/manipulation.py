# Ask the user to enter a sentence
str_manip = input("Enter a sentence: ")

# Calculate and display the length of str_manip
print("Length:", len(str_manip))

# Find the last letter of str_manip and replace every occurrence with @
if len(str_manip) > 0:
    last_letter = str_manip[-1]
    modified_string = str_manip.replace(last_letter, "@")
    print("Modified string:", modified_string)

# Print the last 3 characters in str_manip backwards
if len(str_manip) >= 3:
    last_three = str_manip[-3:]
    backwards = last_three[::-1]
    print("Last 3 characters backwards:", backwards)

# Create a five-letter word from first three and last two characters
if len(str_manip) >= 5:
    new_word = str_manip[:3] + str_manip[-2:]
    print("Five-letter word:", new_word)

# Pause to view output before program exits
input("Press Enter to exit...")
