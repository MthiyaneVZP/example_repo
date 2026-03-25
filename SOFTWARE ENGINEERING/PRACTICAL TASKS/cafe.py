# 1. Create a list called menu that contains at least four items sold in the café
menu = ["Coffee", "Tea", "Sandwich", "Cake"]

# 2. Create a dictionary called stock that contains the stock value for each item on the menu
stock = {
    "Coffee": 50,
    "Tea": 40,
    "Sandwich": 20,
    "Cake": 15
}

# 3. Create a dictionary called price that contains the prices for each item on the menu
price = {
    "Coffee": 3.50,
    "Tea": 2.50,
    "Sandwich": 8.00,
    "Cake": 5.00
}

# 4. Calculate the total worth of the stock in the café
total_stock = 0

for item in menu:
    item_value = stock[item] * price[item]
    total_stock = total_stock + item_value

print("Menu:", menu)
print("Stock:", stock)
print("Price:", price)
print("Total Stock Worth: R" + str(total_stock))
