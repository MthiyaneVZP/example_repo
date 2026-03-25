# This example program is meant to demonstrate errors.
 
# There are some errors in this program. Run the program, look at the error messages, and find and fix the errors.

animal = "Lion"  # Fixed: NameError - Added quotes to make it a string literal (was trying to use undefined variable Lion)
animal_type = "cub"  # Correct: This is already a string
number_of_teeth = 16  # Correct: This is already an integer

# Fixed: SyntaxError - Added 'f' prefix to make it an f-string and corrected the placeholder for number_of_teeth
full_spec = f"This is a {animal}. It is a {number_of_teeth} and it has {animal_type} teeth"

print(full_spec)  # Fixed: SyntaxError - Added parentheses to print function (Python 3 syntax)
