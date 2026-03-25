"""
Inventory Management Program
Reads shoe data from inventory.txt and provides various inventory management functions.
"""

# ========================
# Shoe Class Definition
# ========================

class Shoe:
    """A class to represent a shoe in the inventory."""
    
    def __init__(self, country, code, product, cost, quantity):
        """
        Initialize a Shoe object with the given attributes.
        
        Args:
            country: The country of origin
            code: The product code/SKU
            product: The product name
            cost: The cost of the shoe
            quantity: The quantity in stock
        """
        self.country = country
        self.code = code
        self.product = product
        self.cost = float(cost)
        self.quantity = int(quantity)
    
    def get_cost(self):
        """Returns the cost of the shoes."""
        return self.cost
    
    def get_quantity(self):
        """Returns the quantity of the shoes."""
        return self.quantity
    
    def __str__(self):
        """
        Returns a string representation of a Shoe object.
        
        Returns:
            A formatted string with shoe details.
        """
        return (f"Country: {self.country}\n"
                f"Code: {self.code}\n"
                f"Product: {self.product}\n"
                f"Cost: R{self.cost:.2f}\n"
                f"Quantity: {self.quantity}")


# ========================
# Global Variables
# ========================

shoes_list = []  # Empty list to store Shoe objects


# ========================
# Function Definitions
# ========================

def read_shoes_data():
    """
    Reads shoe data from inventory.txt and creates Shoe objects.
    Uses try-except blocks for error handling.
    Skips the first line (header).
    """
    try:
        with open("inventory.txt", "r") as file:
            # Skip the first line (header)
            next(file)
            
            for line in file:
                try:
                    line = line.strip()
                    if line:  # Skip empty lines
                        parts = line.split(",")
                        if len(parts) == 5:
                            country = parts[0]
                            code = parts[1]
                            product = parts[2]
                            cost = float(parts[3])
                            quantity = int(parts[4])
                            
                            shoe = Shoe(country, code, product, cost, quantity)
                            shoes_list.append(shoe)
                except ValueError as e:
                    print(f"Error parsing line: {line}. Error: {e}")
                    
    except FileNotFoundError:
        print("Error: inventory.txt file not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def capture_shoes():
    """
    Allows a user to capture data about a shoe and create a Shoe object.
    Appends the shoe object to the shoes_list.
    """
    print("\n--- Capture New Shoe ---")
    
    try:
        country = input("Enter country: ")
        code = input("Enter product code: ")
        product = input("Enter product name: ")
        cost = float(input("Enter cost: "))
        quantity = int(input("Enter quantity: "))
        
        shoe = Shoe(country, code, product, cost, quantity)
        shoes_list.append(shoe)
        
        # Also save to file
        with open("inventory.txt", "a") as file:
            file.write(f"\n{country},{code},{product},{cost},{quantity}")
        
        print("Shoe captured successfully!")
        
    except ValueError:
        print("Error: Invalid input. Please enter valid numbers for cost and quantity.")
    except Exception as e:
        print(f"An error occurred: {e}")


def view_all():
    """
    Iterates over the shoes_list and prints the details of each shoe.
    Uses tabulate-like formatting for a table display.
    """
    print("\n" + "=" * 70)
    print("                          SHOE INVENTORY")
    print("=" * 70)
    
    if not shoes_list:
        print("No shoes in inventory.")
        return
    
    # Print header
    print(f"{'Country':<15} {'Code':<10} {'Product':<25} {'Cost':<12} {'Quantity'}")
    print("-" * 70)
    
    # Print each shoe
    for shoe in shoes_list:
        print(f"{shoe.country:<15} {shoe.code:<10} {shoe.product:<25} R{shoe.cost:<10.2f} {shoe.quantity}")
    
    print("=" * 70)


def re_stock():
    """
    Finds the shoe object with the lowest quantity.
    Asks the user if they want to add more quantity.
    Updates the quantity in both the list and the file.
    """
    if not shoes_list:
        print("No shoes in inventory.")
        return
    
    # Find the shoe with the lowest quantity
    lowest_shoe = min(shoes_list, key=lambda s: s.quantity)
    
    print("\n--- Restock Item ---")
    print(f"Lowest quantity item: {lowest_shoe.product}")
    print(f"Current quantity: {lowest_shoe.quantity}")
    
    try:
        response = input("Do you want to add more quantity? (yes/no): ").lower()
        
        if response == "yes":
            additional = int(input("Enter quantity to add: "))
            lowest_shoe.quantity += additional
            
            # Update the file
            update_inventory_file()
            
            print(f"Quantity updated. New quantity: {lowest_shoe.quantity}")
        else:
            print("No changes made.")
            
    except ValueError:
        print("Error: Please enter a valid number.")
    except Exception as e:
        print(f"An error occurred: {e}")


def search_shoe():
    """
    Searches for a shoe from the list using the shoe code.
    Returns and prints the shoe object.
    """
    if not shoes_list:
        print("No shoes in inventory.")
        return
    
    code = input("\nEnter the shoe code to search: ")
    
    for shoe in shoes_list:
        if shoe.code == code:
            print("\n--- Shoe Found ---")
            print(str(shoe))
            return shoe
    
    print(f"Shoe with code '{code}' not found.")
    return None


def value_per_item():
    """
    Calculates the total value for each item.
    Formula: value = cost * quantity
    Prints this information for all shoes.
    """
    print("\n" + "=" * 70)
    print("                      VALUE PER ITEM")
    print("=" * 70)
    print(f"{'Product':<30} {'Cost':<12} {'Quantity':<10} {'Value'}")
    print("-" * 70)
    
    for shoe in shoes_list:
        value = shoe.get_cost() * shoe.get_quantity()
        print(f"{shoe.product:<30} R{shoe.cost:<10.2f} {shoe.quantity:<10} R{value:.2f}")
    
    print("=" * 70)


def highest_qty():
    """
    Determines the product with the highest quantity.
    Prints this shoe as being for sale.
    """
    if not shoes_list:
        print("No shoes in inventory.")
        return
    
    # Find the shoe with the highest quantity
    highest_shoe = max(shoes_list, key=lambda s: s.quantity)
    
    print("\n--- Item for Sale ---")
    print(f"The following item is for sale (highest stock):")
    print(str(highest_shoe))


def update_inventory_file():
    """
    Updates the inventory.txt file with current shoe data.
    """
    try:
        with open("inventory.txt", "w") as file:
            # Write header
            file.write("Country,Code,Product,Cost,Quantity\n")
            
            # Write each shoe
            for shoe in shoes_list:
                file.write(f"{shoe.country},{shoe.code},{shoe.product},{shoe.cost},{shoe.quantity}\n")
                
    except Exception as e:
        print(f"Error updating file: {e}")


# ========================
# Main Menu
# ========================

def main():
    """Main function to run the inventory management program."""
    
    # Load data from file on startup
    read_shoes_data()
    
    while True:
        print("\n" + "=" * 50)
        print("      INVENTORY MANAGEMENT SYSTEM")
        print("=" * 50)
        print("1. View all shoes")
        print("2. Capture new shoe")
        print("3. Search for a shoe")
        print("4. Restock lowest quantity item")
        print("5. View value per item")
        print("6. View highest quantity item (for sale)")
        print("7. Exit")
        print("=" * 50)
        
        try:
            choice = input("Enter your choice (1-7): ")
            
            if choice == "1":
                view_all()
            elif choice == "2":
                capture_shoes()
            elif choice == "3":
                search_shoe()
            elif choice == "4":
                re_stock()
            elif choice == "5":
                value_per_item()
            elif choice == "6":
                highest_qty()
            elif choice == "7":
                print("\nThank you for using the Inventory Management System. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")
                
        except ValueError:
            print("Invalid input. Please enter a number.")
        except Exception as e:
            print(f"An error occurred: {e}")


# ========================
# Program Entry Point
# ========================

if __name__ == "__main__":
    main()
