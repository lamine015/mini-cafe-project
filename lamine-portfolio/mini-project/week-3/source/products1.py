from employee import employee_menu

products_hot = ["Espresso", "Mocha", "Flat white", "Capuccino", "Latte", "Chai"]
products_cold = ["Milkshake", "Smoothie", "Orange Juice", "Coffee Frappe"]
products_food = ["Cookies", "Croissant", "Lotus Milk Cake", "Choc Fudge Cake", "tiramesu", "Dubai Choc Cake"]

menu = {

    "hot drinks": ["Espresso", "Mocha", "Flat white", "Capuccino", "Latte", "Chai"],

    "cold drinks": ["Milkshake", "Smoothie", "Orange Juice", "Coffee Frappe"],

    "pasteries & cakes": ["Cookies", "Croissant", "Lotus Milk Cake", "Choc Fudge Cake", "tiramesu", "Dubai Choc Cake"]

}
category_map = {
    1: "hot drinks",
    2: "cold drinks",
    3: "pasteries & cakes"
}

def user_selection_hot():

    selection = int(input("pleasse select an option"))
    if selection <=  5:
        print("\nSuccessfully added to basket: ")
    else:
        print("Invalid Number")

def user_selection_cold():

    selection = int(input("pleasse select an option"))
    if selection <=  3:
        print("\nSuccessfully added to basket: ")
    else:
        print("Invalid Number")

def user_selection_food():

    selection = int(input("pleasse select an option"))
    if selection <=  5:
        print("\nSuccessfully added to basket: ")
    else:
        print("Invalid Number")

def category_selection():
    print("Select a category: \n")
    print("1- HOT DRINKS")
    print("2- COLD DRINKS")
    print("3- PASTERIES & CAKE")
    print("0- Return to Main menu")

def category_selection_add():
        while True:
            print("Select a category: \n")
            print("1- HOT DRINKS")
            print("2- COLD DRINKS")
            print("3- PASTERIES & CAKE")
            print("0- Return to Main menu")

            try:
                choice = int(input("Select an option: "))
            except ValueError:
                    print("Invalid input. Please select an option from list. ")
                    return
            if choice == 1:
                select_item_menu_cat("hot drinks")
            elif choice == 2:
                select_item_menu_cat("cold drinks")
            elif choice == 3:
                select_item_menu_cat("pasteries & cakes")
            elif choice == 0:
                print("Returning to main menu.")
                break
            else:
                print("Invalid choice. Please try again.")

def select_item_menu_cat(category_name):
    items = menu[category_name]
    print(f"\n{category_name.title()} Menu:")
    for index, item in enumerate(items):
        print(f"{index} - {item}")

    try:
        item_choice = int(input("Select an item by index: "))
        if 0 <= item_choice < len(items):
            print(f"You selected: {items[item_choice]}")
        else:
            print("Invalid index. Please try again.")
    except ValueError:
        print("Invalid input. Please enter a number.")


def hot_menu():
    print("\nHOT DRINKS MENU\n")
    for index in range(0,len(products_hot)):
        print(f"{index}- {products_hot[index]}")

def cold_menu():
    print("\nCOLD DRINKS MENU\n")
    for index in range(0,len(products_cold)):
        print(f"{index}- {products_cold[index]}")

def food_menu():
    print("\nPASTRIES & CAKES MENU\n")
    for index in range(0,len(products_food)):
        print(f"{index}- {products_food[index]}")

def display_category(category_key):
    items = menu.get(category_key)
    if not items:
        print(f"No items in '{category_key}'.")
        return
    
    print(f"\n{category_key.upper()} MENU")
    for idx, item in enumerate(items):
        print(f"{idx} - {item['name']} — £{item['price']:.2f}")

def product_menu():
    while True:
        print("\nProduct menu options: \n")
        print("1- View all products")
        print("2- Add new product")
        print("3- Update product")
        print("4- Delete product")
        print("0- Return to Main Menu\n")

        try:
            product_choice = int(input("Select an option: "))
        except ValueError:
            print("Invalid input. Please enter valid option from list. ")
            continue
        if product_choice == 1:
            print("VIEW PRODUCTS\n")
            category_selection()
            try:
                category_view = int(input("\nSelect an option: "))
            except ValueError:
                print("Invalid input. Please try again.")
                continue
            if category_view == 1:
                display_category("hot drinks")
            elif category_view == 2:
                display_category("cold drinks")
            elif category_view == 3:
                display_category("pasteries & cakes")
            elif category_view == 0:
                continue
            else:
                print("Invalid input. Please try again.")
                continue

            input("\nPress Enter to return to the product menu.")
                    

        elif product_choice == 2:
            while True:
                print("ADD PRODUCT\n")
                category_selection()
                try:
                    category_add = int(input("\nSelect an option: "))
                except ValueError:
                    print("Invalid input. Please try again.")
                    continue
                if category_add == 1:
                    new_hot = input("Add new HOT:\n").strip()
                    try:
                        price = float(input("Enter price for the new hot drink: "))
                        if price < 0:
                            raise ValueError("Price cannot be negative.")
                    except ValueError as e:
                        print(f"Invalid price input: {e}")
                        continue
                    menu["hot drinks"].append({"name": new_hot, "price": price})
                    print(f"New item added: {menu['hot drinks']}")

                elif category_add == 2:
                    new_cold = input("Add new COLD:\n").strip()
                    try:
                        price = float(input("Enter price for the new cold drink: "))
                        if price < 0:
                            raise ValueError("Price cannot be negative.")
                    except ValueError as e:
                        print(f"Invalid price input: {e}")
                        continue
                    menu["cold drinks"].append({"name": new_cold, "price": price})
                    print(f"New item added: {menu['cold drinks']}")

                elif category_add == 3:
                    new_food = input("Add new SNACK\n").strip()
                    try:
                        price = float(input("Enter price for the new snack: "))
                        if price < 0:
                            raise ValueError("Price cannot be negative.")
                    except ValueError as e:
                        print(f"Invalid price input: {e}")
                        continue
                    menu["pasteries & cakes"].append({"name": new_food, "price": price})
                    print(f"New item added: {menu['pasteries & cakes']}")

                elif category_add == 0:
                    product_menu()
                    break

                else:
                    print("Invalid input. Please try again.")

        elif product_choice == 3:
            while True:
                print("\nUPDATE PRODUCT\n")
                category_selection()
                try:
                    category_update = int(input("\nSelect an option: "))
                    if category_update == 0:
                        product_menu()
                        break
                    if category_update not in category_map:
                        print("Invalid input. Please try again.")
                        continue
                except ValueError:
                    print("Invalid input. Please enter a number.")
                    continue

                category_name = category_map[category_update]
                items = menu[category_name]

                # Show current items
                print(f"\nCurrent items in {category_name.strip().title()}:")
                for index, item in enumerate(items):
                    print(f"{index}- {item}")

                try:
                    product_index = int(input("Enter product index to update: "))
                    if 0 <= product_index < len(items):
                        current_name = items[product_index]
                        print(f"Currently selected: {current_name["name"]} - £{current_name["price"]:.2f}")
                        new_product_name = input("Enter new product name: ").strip()
                        try:
                            new_price = float(input("Enter new price: "))
                            if new_price < 0:
                                raise ValueError("Price cannot be negative.")
                        except ValueError as e:
                            print(f"Invalid price input: {e}")
                            continue

                        current_name["name"] = new_product_name
                        current_name["price"] = new_price
                        # Update the item in the list
                        print(f"Product '{current_name}' updated to: {new_product_name} - £{new_price:.2f} successfully.")
                    else:
                        print("Invalid index. Please select a valid product.")
                except ValueError:
                    print("Invalid input. Please enter a valid number.")            

        elif product_choice == 4:
            while True:
                print("\nDELETE PRODUCT\n")
                category_selection()
                try:
                    category_delete = int(input("\nSelect an option: "))
                    if category_delete == 0:
                        product_menu()
                        break
                    if category_delete not in category_map:
                        print("Invalid input. Please try again.")
                        continue
                except ValueError:
                    print("Invalid input. Please enter a number.")
                    continue

                category_name = category_map[category_delete]
                items = menu[category_name]

                # Show current products
                print(f"\nProducts in {category_name.strip().title()}:")
                for index, item in enumerate(items):
                    print(f"{index}- {item}")

                try:
                    product_index = int(input("Enter index of product to delete: "))
                    if 0 <= product_index < len(items):
                        removed_product = items.pop(product_index)
                        print(f"'{removed_product}' deleted successfully from {category_name.strip().title()}.")
                    else:
                        print("Invalid index. Try again.")
                except ValueError:
                    print("Invalid input. Please enter a valid number.")

        elif product_choice == 0:
            save_products_csv()
            employee_menu()

        else:
            print("Invalid input. Please try again.")
