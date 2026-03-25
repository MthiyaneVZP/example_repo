"""
Starting template for creating an email simulator program using
classes, methods, and functions.

This template provides a foundational structure to develop your own
email simulator. It includes placeholder functions and conditional statements
with 'pass' statements to prevent crashes due to missing logic.
Replace these 'pass' statements with your implementation once you've added
the required functionality to each conditional statement and function.

Note: Throughout the code, update comments to reflect the changes and logic
you implement for each function and method.
"""

# --- OOP Email Simulator --- #

# --- Email Class --- #
# Create the class, constructor and methods to create a new Email object.

class Email:
    """Class to represent an email object."""
    
    def __init__(self, email_address, subject_line, email_content):
        """Initialize the email with sender address, subject, and content."""
        self.email_address = email_address
        self.subject_line = subject_line
        self.email_content = email_content
        self.has_been_read = False
    
    def mark_as_read(self):
        """Mark the email as read by setting has_been_read to True."""
        self.has_been_read = True


# --- Functions --- #
# Build out the required functions for your program.

# Initialize an empty list to store email objects
inbox = []


def populate_inbox():
    """Create 3 sample emails and add them to the inbox list."""
    # Sample email 1
    email1 = Email(
        "welcome@hyperiondev.com",
        "Welcome to HyperionDev!",
        "Hello and welcome to HyperionDev! We're excited to have you on board."
    )
    inbox.append(email1)
    
    # Sample email 2
    email2 = Email(
        "bootcamp@hyperiondev.com",
        "Great work on the bootcamp!",
        "Congratulations on completing another module! Keep up the excellent work."
    )
    inbox.append(email2)
    
    # Sample email 3
    email3 = Email(
        "marks@hyperiondev.com",
        "Your excellent marks!",
        "Great news! You've achieved outstanding marks in your recent assessment."
    )
    inbox.append(email3)


def list_emails():
    """Create a function that prints each email's subject line alongside its corresponding index number."""
    print("\n--- Your Inbox ---")
    if not inbox:
        print("Your inbox is empty.")
    else:
        for index, email in enumerate(inbox):
            print(f"{index} {email.subject_line}")


def read_email(index):
    """Create a function that displays the email_address, subject_line, and email_content attributes."""
    if index < 0 or index >= len(inbox):
        print("\nInvalid email index. Please try again.")
        return
    
    email = inbox[index]
    
    print(f"\n--- Email Details ---")
    print(f"From: {email.email_address}")
    print(f"Subject: {email.subject_line}")
    print(f"Content: {email.email_content}")
    
    # Mark the email as read
    email.mark_as_read()
    print(f"\nEmail from {email.email_address} marked as read.")


def view_unread_emails():
    """Create a function that displays all unread Email object subject lines."""
    print("\n--- Unread Emails ---")
    unread_found = False
    for index, email in enumerate(inbox):
        if not email.has_been_read:
            print(f"{index} {email.subject_line}")
            unread_found = True
    
    if not unread_found:
        print("No unread emails.")


# --- Lists --- #
# Initialise an empty list outside the class to store the email objects.

# --- Email Program --- #

# Call the function to populate the inbox for further use in your program.
populate_inbox()

# Fill in the logic for the various menu operations.

# Display the menu options for each iteration of the loop.
while True:
    user_choice = int(
        input(
            """\nWould you like to:
    1. Read an email
    2. View unread emails
    3. Quit application

    Enter selection: """
        )
    )

    if user_choice == 1:
        # Add logic here to read an email
        list_emails()
        if inbox:
            try:
                email_index = int(input("\nEnter the index number of the email you want to read: "))
                read_email(email_index)
            except ValueError:
                print("\nInvalid input. Please enter a valid number.")
    
    elif user_choice == 2:
        # Add logic here to view unread emails
        view_unread_emails()
    
    elif user_choice == 3:
        # Add logic here to quit application.
        print("\nThank you for using the email simulator. Goodbye!")
        break
    
    else:
        print("\nOops - incorrect input.")
