# Student Registration Program
# This program registers students for an exam venue

# Ask user how many students are registering
num_students = int(input("How many students are registering? "))

# Open the file in write mode
with open("SOFTWARE ENGINEERING/PRACTICAL TASKS/reg_form.txt", "w") as file:
    # Create a for loop that runs for the number of students
    for i in range(num_students):
        # Ask user to enter the student ID number
        student_id = input(f"Enter student {i + 1} ID number: ")
        
        # Write the student ID to the file
        file.write(student_id + "\n")
        
        # Write a dotted line for the student to sign when they arrive
        file.write("-" * 30 + "\n")

print(f"Registration complete! {num_students} student(s) have been registered.")
print("The attendance register has been saved to reg_form.txt")
