# Read data from DOB.txt and print names and birthdates in separate sections

# Open and read the file
with open("SOFTWARE ENGINEERING/PRACTICAL TASKS/DOB.txt", "r") as file:
    lines = file.readlines()

# Lists to store names and birthdates
names = []
birthdates = []

# Process each line
for line in lines:
    line = line.strip()
    if line:
        # Split the line into parts
        parts = line.split()
        
        # First two parts are the name (first name and last name)
        name = parts[0] + " " + parts[1]
        
        # Rest of the parts are the birthdate (day, month, year)
        birthdate = " ".join(parts[2:])
        
        names.append(name)
        birthdates.append(birthdate)

# Print names section
print("=" * 30)
print("NAMES")
print("=" * 30)
for name in names:
    print(name)

# Print birthdates section
print("\n" + "=" * 30)
print("BIRTHDATES")
print("=" * 30)
for birthdate in birthdates:
    print(birthdate)

# Wait for user to exit gracefully
input("\nPress Enter to exit...")


