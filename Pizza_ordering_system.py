"""
Name:isaackabunga
Date:02/11/2025
Problem:This program displays a pizza ordering menu,pizza choice,toppings,quantity
and total pizza price summary and allows the user to input choices
Version:1.0
"""
# The first function displays the pizza menu with pizza choices 1,2,3
def display_menu():
    """Displays the pizza menu."""
    print("Pizza Menu:")
    print("1. Small Cheese Pizza - $12.00")
    print("2. Medium Cheese Pizza - $14.00")
    print("3. Large Cheese Pizza - $16.00")

#The second function prompts the user to select a choice with empty parament and argument as input
def get_pizza_choice():
    """Prompts the user to select a pizza size."""
    while True:
        choice = input("Select your pizza size (1-3): ")
        if choice in ['1', '2', '3']:
            return int(choice)
        print("Invalid choice. Please select a valid pizza size.")

# The third function prompts the user to select toppings
def get_toppings():
    """Prompts the user to select toppings."""
    toppings = {
        'tomatoes': 0,
        'spinach': 0,
        'olives': 0
    }
#The for loop is used to select between topping selections
    for topping in toppings.keys():
        choice = input(f"Do you want {topping}? (1 for Yes, 0 for No): ")
        if choice == '1':
            toppings[topping] = 1
    return toppings

# This function allows the user to select quantity
def get_quantity():
    """Prompts the user for the quantity of pizzas."""
    while True:
        quantity = input("How many pizzas would you like to order? ")
        if quantity.isdigit() and int(quantity) > 0:
            return int(quantity)
        print("Invalid input. Please enter a positive number.")

#This function calculates the total price of pizza size,toppings and quantity
def calculate_total(pizza_size, toppings, quantity):
    """Calculates the total price of the order."""
    prices = {1: 12.00, 2: 14.00, 3: 16.00}
    total = prices[pizza_size] * quantity
    total += sum(toppings[topping] * 1.50 for topping in toppings) * quantity
    return total

#The function displays the order summary
def display_order_summary(pizza_size, toppings, quantity, total_cost):
    """Displays the order summary."""
    sizes = {1: "Small", 2: "Medium", 3: "Large"}
    selected_toppings = [topping for topping, selected in toppings.items() if selected]

    print("\nOrder Summary:")
    print(f"Pizza Size: {sizes[pizza_size]}")
    print(f"Toppings: {', '.join(selected_toppings) if selected_toppings else 'None'}")
    print(f"Quantity: {quantity}")
    print(f"Total Cost: ${total_cost:.2f}")

#The main function to call other user defined functions outside oe inside the program
def main():
    """Main function to run the pizza ordering program."""
    display_menu()
    pizza_size = get_pizza_choice()
    toppings = get_toppings()
    quantity = get_quantity()
    total_cost = calculate_total(pizza_size, toppings, quantity)
    display_order_summary(pizza_size, toppings, quantity, total_cost)

#The main function is invoked to start the program
if __name__ == "__main__":
    main()
