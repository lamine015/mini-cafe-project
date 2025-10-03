from products1 import menu

basket = {}
orders = []

def customer_menu():
    print("\nWelcome to Cake&Co'.")
    print("\nMain Menu:")
    print("1- View products")
    print("2- Make an order")
    print("0- Exit")

    while True:
        try:
            options = int(input("Select an option: "))
        except ValueError:
            print("Invalid input. Please select an option from list. ")
            return
        if options == 1:
            display_menu()
            while True:
                try:
                    return_menu = int(input("\nPress 0 to return: "))
                except ValueError:
                    print("Enter a valid number.")  
                    continue  
                if return_menu == 0:
                    customer_menu()
                    break
                else:
                    print("Invalid input, press 0 to return.")
                   
        
        elif options == 2:
                basket_menu()

        elif options == 0:
            quit()

def display_menu():
    for category, items in menu.items():
        print(f"{category.capitalize()}:")
        for index, item in enumerate(items, start=1):
            print(f" {index}- {item["name"]} - £{item["price"]:.2f}")
        print("=" * 30)

def display_basket():
    if not basket:
        print("\nYour basket is empty.")
    else:
        print("\nYour basket contains:")
        for item, qty in basket.items():
            print(f" - {item}: {qty}")

def remove_basket():
    if not basket:
        print("Basket currently empty.")
        return
    
    print("\nCurrent items in your basket:")
    for item, qty in basket.items():
        print(f" - {item}: {qty}")
    
    item_remove = input("Enter the name of the item you wish to remove: ")

    if item_remove in basket:
        try:
            remove_item_qty = int(input(f"Enter quantity you wish to remove from '{item_remove}': "))
            if remove_item_qty <= 0:
                raise ValueError
        except ValueError:
            print("Please enter a valid number for quantity")
            return
        if remove_item_qty >= basket[item_remove]:
            del basket[item_remove]
            print(f"Removed '{item_remove}' from your basket.")
        else:
            basket[item_remove] -= remove_item_qty
            print(f"Removed {remove_item_qty} x {item_remove} from your basket.")
    else:
        print(f"{item_remove} is not in your basket")

def check_item_menu_dict(item_name):
    for items in menu.values():
        for item in items:
            if item_name.lower() == item["name"].lower():
                return True
    return False

def basket_menu():
    display_menu()
    while True:
        print("ORDER OPTIONS\n")
        print("1- Add item")
        print("2- Remove item")
        print("3- View ORDER")
        print("4- Complete ORDER")
        print("0- Return to Main Menu\n")

        try:
            option = int(input("Choose an option: "))
        except ValueError:
            print("invalid input. Please enter a number.")
            continue
        
    
        if option == 1:
            customer_basket()
    
        elif option == 2:
            remove_basket()
        elif option == 3:
            display_basket()

        elif option == 4:
            if not basket:
                print("\nUnable to complete Order.")
                print("Your basket is empty.\n")
                print("Select a different option.\n")
                continue
            customer = customer_info()

            order_id = len(orders) + 1
            new_order = {
                "Order ID": order_id,
                "Customer name": customer["Full Name"],
                "Customer address": customer["Address"],
                "Customer phone": customer["Phone"],
                "Status": "preparing"
            }
            orders.append(new_order)
            save_orders_csv() 
            print("\nSit tight! Your order is in preparation and be with you shortly. ")
            print("Thank you for your order\n")
            quit()
            

        elif option == 0:
            customer_menu()

        else:
            print("Invalid input. Please choose valid option from list.\n")

def customer_info():
    print("Please provide your information to complete your order.")

    name = input("Full name: ").strip()
    phone = input("Phone number: ").strip()
    while not (phone.isdigit() and len(phone) in [10, 11]):
        phone = input("INVALID. Enter a valid UK phone number (10 or 11 digits, digits only): ").strip()
    address = input("address: ")

    return {
        "Full Name": name,
        "Phone": phone,
        "Address": address
    }


def customer_basket():   
    display_menu()
    while True:
        item = input("\nEnter the item you'd like to add to your basket (or type 'done' to finish): ").strip()
        if item.lower() == "done":
            break

        if not check_item_menu_dict(item):
            print("Sorry, that item is not on the menu. Please choose again.")
            continue

        try:
            quantity = int(input(f"Enter quantity for '{item}': "))
            if quantity <= 0:
                raise ValueError
        except ValueError:
            print("Please enter a valid number for quantity.")
            continue

        if item in basket:
            basket[item] += quantity
        else:
            basket[item] = quantity

        print(f"Added {quantity} x {item} to your basket.")

    return basket

customer_menu()
