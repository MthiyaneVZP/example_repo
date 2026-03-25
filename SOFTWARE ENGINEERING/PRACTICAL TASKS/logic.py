# This program demonstrates a LOGIC ERROR
# A logic error occurs when the program runs without crashing
# but produces incorrect results due to flawed logic

# Calculate the area of a rectangle
width = 5
height = 10

# Logic error: Using addition instead of multiplication
# The correct formula for area is width * height
area = width + height  # This is WRONG - should be width * height

print("Rectangle width:", width)
print("Rectangle height:", height)
print("Calculated area:", area)
print("Expected area:", width * height)
