class Course:
    # Class attribute for the course name
    name = "Fundamentals of Computer Science"

    # Class attribute for the contact website
    contact_website = "www.hyperiondev.com"

    # Method to display contact details
    def contact_details(self):
        print("Please contact us by visiting", self.contact_website)

    # Method to display head office location
    def head_office(self):
        print("Cape Town")


# Subclass of Course
class OOPCourse(Course):
    # Constructor to initialise attributes with default values
    def __init__(self):
        self.description = "OOP Fundamentals"
        self.trainer = "Mr Anon A. Mouse"

    # Method to display what the course is about and the trainer name
    def trainer_details(self):
        print("This course is about", self.description)
        print("The trainer is", self.trainer)

    # Method to display the course ID number
    def show_course_id(self):
        print("#12345")


# Create an instance of the OOPCourse subclass
course_1 = OOPCourse()

# Call the methods
course_1.contact_details()
course_1.trainer_details()
course_1.show_course_id()
