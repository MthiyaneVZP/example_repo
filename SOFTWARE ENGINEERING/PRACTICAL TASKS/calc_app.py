"""
Calculator Application
Allows users to perform calculations or view previous calculations from equations.txt
"""

import os


def display_menu():
    """Display the main menu options."""
    print("\n" + "=" * 40)
    print("       CALCULATOR APPLICATION")
    print("=" * 40)
    print("1. Perform a calculation")
    print("2. Print previous equations")
    print("3. Exit")
    print("=" * 40)


def get_user_choice():
    """Get and validate user's menu choice."""
    while True:
        try:
            choice = input("\nEnter your choice (1, 2, or 3): ").strip()
            if choice in ['1', '2', '3']:
                return choice
            else:
                print("Error: Please enter 1, 2, or 3.")
        except KeyboardInterrupt:
            print("\nExiting program...")
            exit()
        except Exception as e:
            print(f"Error: Invalid input. Please try again.")


def get_number(prompt):
    """Get and validate a simple number (integer) from the user."""
    while True:
        try:
            value = input(prompt).strip()
            number = int(value)
            return number
        except ValueError:
            print("Error: Please enter a valid integer.")
        except KeyboardInterrupt:
            print("\nExiting program...")
            exit()
        except Exception as e:
            print(f"Error: Invalid input. Please try again.")


def get_operation():
    """Get and validate the operation from the user."""
    valid_operations = ['+', '-', '*', '/']
    
    while True:
        try:
            operation = input("Enter operation (+, -, *, /): ").strip()
            if operation in valid_operations:
                return operation
            else:
                print("Error: Please enter a valid operation (+, -, *, or /).")
        except KeyboardInterrupt:
            print("\nExiting program...")
            exit()
        except Exception as e:
            print(f"Error: Invalid input. Please try again.")


def perform_calculation(num1, num2, operation):
    """Perform the calculation based on the operation."""
    try:
        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                return None, "Error: Division by zero is not allowed."
            result = num1 // num2
        
        return result, None
    except Exception as e:
        return None, f"Error during calculation: {str(e)}"


def format_equation(num1, num2, operation, result):
    """Format the equation as a string."""
    return f"{num1} {operation} {num2} = {result}"


def save_equation(equation):
    """Save the equation to equations.txt."""
    try:
        with open("equations.txt", "a") as file:
            file.write(equation + "\n")
        return True, None
    except PermissionError:
        return False, "Error: Permission denied. Cannot write to file."
    except Exception as e:
        return False, f"Error: Could not save equation. {str(e)}"


def read_equations():
    """Read and display previous equations from equations.txt."""
    try:
        if not os.path.exists("equations.txt"):
            return False, "Error: equations.txt file does not exist. No previous calculations found."
        
        with open("equations.txt", "r") as file:
            content = file.read()
        
        if not content.strip():
            return False, "No previous equations found in equations.txt."
        
        return True, content
    except PermissionError:
        return False, "Error: Permission denied. Cannot read from file."
    except Exception as e:
        return False, f"Error: Could not read equations. {str(e)}"


def perform_calculation_flow():
    """Flow for performing a calculation."""
    print("\n--- Perform Calculation ---")
    
    # Get first number
    num1 = get_number("Enter first number: ")
    
    # Get operation
    operation = get_operation()
    
    # Get second number
    num2 = get_number("Enter second number: ")
    
    # Perform calculation
    result, error = perform_calculation(num1, num2, operation)
    
    if error:
        print(f"\n{error}")
        return
    
    # Display result
    equation = format_equation(num1, num2, operation, result)
    print(f"\nResult: {equation}")
    
    # Save to file
    success, save_error = save_equation(equation)
    if success:
        print("Equation saved to equations.txt")
    else:
        print(save_error)


def print_equations_flow():
    """Flow for printing previous equations."""
    print("\n--- Previous Equations ---")
    
    success, content = read_equations()
    
    if success:
        print("\nPrevious calculations:")
        print("-" * 40)
        print(content)
        print("-" * 40)
    else:
        print(content)


def main():
    """Main function to run the calculator application."""
    print("Welcome to the Calculator Application!")
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == '1':
            perform_calculation_flow()
        elif choice == '2':
            print_equations_flow()
        elif choice == '3':
            print("\nThank you for using the Calculator Application. Goodbye!")
            break


if __name__ == "__main__":
    main()
