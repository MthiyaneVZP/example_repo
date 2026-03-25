# Get user inputs for person details
name = input("Enter person's name: ")
age = int(input("Enter person's age: "))
hair_color = input("Enter person's hair colour: ")
eye_color = input("Enter person's eye colour: ")


# Adult class with attributes and method
class Adult:
    def __init__(self, name, age, eye_color, hair_color):
        self.name = name
        self.age = age
        self.eye_color = eye_color
        self.hair_color = hair_color

    def can_drive(self):
        print(f"{self.name} is old enough to drive.")


# Child subclass that overrides can_drive() method
class Child(Adult):
    def can_drive(self):
        print(f"{self.name} is too young to drive.")


# Logic to determine if person is 18 or older
if age >= 18:
    person = Adult(name, age, eye_color, hair_color)
else:
    person = Child(name, age, eye_color, hair_color)

# Call the can_drive method to print whether the person can drive
person.can_drive()
