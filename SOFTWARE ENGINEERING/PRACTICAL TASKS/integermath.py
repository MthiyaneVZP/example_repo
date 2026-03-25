# Integer Math Calculator
# This program asks the user for 3 integers and performs various calculations

# Get three integers from the user
num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))
num3 = int(input("Enter the third integer: "))

# Perform calculations
sum_all = num1 + num2 + num3
first_minus_second = num1 - num2
third_times_first = num3 * num1
sum_divided_by_first = sum_all / num1

# Display results
print("\n--- Results ---")
print(f"Sum of all numbers: {sum_all}")
print(f"First number minus second number: {first_minus_second}")
print(f"Third number multiplied by first number: {third_times_first}")
print(f"Sum of all 3 numbers divided by the first number: {sum_divided_by_first}")

# Allow user to gracefully exit
input("\nPress Enter to exit...")
