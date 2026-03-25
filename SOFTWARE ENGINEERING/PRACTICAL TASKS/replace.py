# Save the sentence as a single string
sentence = "The!quick!brown!fox!jumps!over!the!lazy!dog."

# Replace every "!" with a blank space
result = sentence.replace("!", " ")

# Convert to uppercase
result = result.upper()

# Reverse the sentence using slicing
result = result[::-1]

print(result)

# Pause the program to view the output
input("Press Enter to exit...")
