# Import the statistics module
import statistics

# Step 1: Ask user to input 10 floats and store in a list
numbers = []
print("Please enter 10 float numbers (whole numbers or decimals):")

for i in range(10):
    while True:
        try:
            value = float(input(f"Enter number {i + 1}: "))
            numbers.append(value)
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

# Step 2: Find the total of all the numbers and print the result
total = sum(numbers)
print(f"\nTotal of all numbers: {total}")

# Step 3: Find the index of the maximum and print the result
max_index = numbers.index(max(numbers))
print(f"Index of the maximum value: {max_index}")

# Step 4: Find the index of the minimum and print the result
min_index = numbers.index(min(numbers))
print(f"Index of the minimum value: {min_index}")

# Step 5: Calculate the average (mean) and round to 2 decimal places
average = round(sum(numbers) / len(numbers), 2)
print(f"Average (mean): {average}")

# Step 6: Find the median number and print the result
median = statistics.median(numbers)
print(f"Median: {median}")
