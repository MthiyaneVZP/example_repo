# This example program is meant to demonstrate errors.
 
# There are some errors in this program. Run the program, look at the error messages, and find and fix the errors.

print("Welcome to the error program")  # Fixed: Added parentheses to print function (Python 3 syntax)
print("\n")  # Fixed: Removed indentation error and added parentheses to print function

# Variables declaring the user's age, casting the str to an int, and printing the result
age_Str = "24"  # Fixed: Changed == to = (assignment operator instead of comparison) and removed " years old" to make it a valid integer string
age = int(age_Str)  # This now works because age_Str is just "24"
print("I'm " + str(age) + " years old.")  # Fixed: Converted age to string using str() for concatenation

# Variables declaring additional years and printing the total years of age
years_from_now = 3  # Fixed: Changed from string "3" to integer 3 for proper arithmetic
total_years = age + years_from_now  # Fixed: Now adds two integers correctly

print("The total number of years: " + str(total_years))  # Fixed: Added parentheses to print function, changed "answer_years" string to variable total_years, and converted to string for concatenation

# Variable to calculate the total number of months from the given number of years and printing the result
total_months = total_years * 12  # Fixed: Changed undefined variable 'total' to 'total_years'
print("In 3 years and 6 months, I'll be " + str(total_months) + " months old")  # Fixed: Added parentheses to print function and converted total_months to string for concatenation

# HINT, 330 months is the correct answer  # Fixed: Added space after # to make it a proper comment
