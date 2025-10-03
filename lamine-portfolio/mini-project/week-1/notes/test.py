menu_dict = {
    "hot drinks": ["Espresso", "Mocha", "Flat white", "Capuccino", "Latte", "Chai"],

    "cold drinks": ["Milkshake", "Smoothie", "Orange Juice", "Coffee Frappe"],

    "pasteries & cakes": ["Cookies", "Croissant", "Lotus Milk Cake", "Choc Fudge Cake", "tiramesu", "Dubai Choc Cake"]

}
# all_products = [product for products in menu_dict.values() for product in products]
# customer_order = {}
# def display_menu():
#     for category, items in menu_dict.items():
#         print(f"{category}:")
#         for index, item in enumerate(items, start=1):
#             print(f" {index}- {item}")
#         print("=" * 20)
#     while True:
#         item = input("Enter an item or type 'done' to complete order: ").strip()
#         if item == "done":
#             break
#         if item in all_products:
#             try:
#                 quantity = int(input("Enter quantity: "))
#                 # Get the properly cased item from the menu
#                 for sublist in menu_dict.values():
#                     for menu_item in sublist:
#                         if menu_item.lower() == item.lower():
#                             item_name = menu_item
#                             break
#                 if item_name in customer_order:
#                     customer_order[item_name] += quantity
#                 else:
#                     customer_order[item_name] = quantity
#                 print(f" Successfully added {quantity} x {item_name} to your order.\n")
#             except ValueError:
#                 print(" Quantity must be a number.\n")
#     else:
#         print("That item is not on the menu. Please try again.\n")
            
# print("\n Your Final Order Summary:")
# if customer_order:
#     for item, qty in customer_order.items():
#         print(f"  - {item}: {qty}")
# else:
#     print("  (No items ordered)")            
            
            
            
#             # try:
            #     quantity = int(input("Enter quantity: "))
        
            #     customer_order[item] = quantity
            #     print(f"\nSuccesfully added {quantity} x {item} to order.")
            # except ValueError:
            #     print("Quantity must be a number")
                
    
    # else:
    #     print("Item not found in menu. Please try again.")
# display_menu()

basket = {}

def display_menu():
    print("\nMENU:")
    for category, items in menu_dict.items():
        print(f"\n{category.title()}:")
        for item in items:
            print(f" - {item}")

def add_to_basket(item_name, quantity):
    # Normalize input to ignore case
    item_name = item_name.strip().lower()
    
    # Flatten menu to validate item
    valid_items = {i.lower(): i for sublist in menu_dict.values() for i in sublist}
    
    if item_name in valid_items:
        item_proper = valid_items[item_name]  # Get proper capitalization
        if item_proper in basket:
            basket[item_proper] += quantity
        else:
            basket[item_proper] = quantity
        print(f"Added {quantity} x {item_proper} to your basket.")
    else:
        print("Item not found in menu. Please try again.")

def display_basket():
    if not basket:
        print("\nYour basket is empty.")
        return
    print("\nYour shopping basket:")
    for item, qty in basket.items():
        print(f" - {item}: {qty}")

def main():
    print("Welcome to the Café Ordering System!")
    
    while True:
        display_menu()
        item = input("\nEnter the item you want to add (or type 'done' to finish): ").strip()
        if item.lower() == 'done':
            break
        try:
            quantity = int(input("Enter quantity: "))
            if quantity <= 0:
                print("Please enter a positive number.")
                continue
            add_to_basket(item, quantity)
        except ValueError:
            print("Please enter a valid number.")

    display_basket()

if __name__ == "__main__":
    main()