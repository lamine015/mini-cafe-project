

products_hot = ["Espresso", "Mocha", "Flat white", "Capuccino", "Latte", "Chai"]
products_cold = ["Milkshake", "Smoothie", "Orange Juice", "Coffee Frappe"]
products_food = ["Cookies", "Croissant", "Lotus Milk Cake", "Choc Fudge Cake", "tiramesu", "Dubai Choc Cake"]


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
                while True:
                    hot_menu()
                    try:
                        return_menu = int(input("\nPress 0 to return: "))
                    except ValueError:
                        print("Invalid input. Please try again.")
                        continue

                    if return_menu == 0:
                        product_menu()
                        break
                    else:
                        print("invalid input, press 0 to return. ")
                 
            elif  category_view == 2:
                while True:
                    cold_menu()
                    try:
                        return_menu = int(input("\nPress 0 to return: "))
                    except ValueError:
                        print("Invalid input. Please try again.")
                        continue

                    if return_menu == 0:
                        product_menu()
                        break
                    else:
                        print("Invalid input, press 0 to return.")
                
            elif category_view == 3:
                while True:
                    food_menu()
                    try:
                        return_menu = int(input("\nPress 0 to return: "))
                    except ValueError:
                        print("Invalid input. Please try again.")
                        continue    
                    if return_menu == 0:
                        product_menu()
                        break
                    else:
                            print("Invalid input, press 0 to return.")
            elif category_view == 0:
                    product_menu()

            else:
                print("Invalid input. Please try again.")
                    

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
                    new_hot = input("Add new HOT:\n")
                    products_hot.append(new_hot)
                    print(f"HOT successfully added {products_hot}")

                elif category_add == 2:
                    new_cold = input("Add new COLD:\n")
                    products_cold.append(new_cold)
                    print(f"COLD succesfully added {products_cold}")

                elif category_add == 3:
                    new_food = input("Add new SNACK\n")
                    products_food.append(new_food)
                    print(f"SNACK successfully added {products_food}")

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
                except ValueError:
                    print("Invalid input. Please try again.")
                    continue
                if category_update == 1:
                    hot_menu()
                    try:
                        product_index = int(input("Enter product index: "))
                    except ValueError:
                        print("Invalid input. Please try again.")
                        continue
                    if 0 <= product_index < len(products_hot):
                            current_name = products_hot[product_index]
                            print(f"Currently selected: {current_name}")
                    new_product_name = input("Enter new product name: ")
                    products_hot[product_index] = new_product_name
                    print(f"Product '{current_name}' updated to '{new_product_name}' successfully.")
                    print(products_hot)
                
                elif category_update == 2:
                    cold_menu()
                    try:
                        product_index = int(input("Enter product index: "))
                    except ValueError:
                        print("Invalid input. Please try again.")
                        continue
                    if 0 <= product_index < len(products_cold):
                            current_name = products_cold[product_index]
                            print(f"Currently selected: {current_name}")
                    new_product_name = input("Enter new product name: ")
                    products_cold[product_index] = new_product_name
                    print(f"Product '{current_name}' updated to '{new_product_name}' successfully.")
                    print(products_cold)

                elif category_update == 3:
                    food_menu()
                    try:
                        product_index = int(input("Enter product index: "))
                    except ValueError:
                        print("Invalid input. Please try again.")
                        continue
                    if 0 <= product_index < len(products_food):
                            current_name = products_food[product_index]
                            print(f"Currently selected: {current_name}")
                    new_product_name = input("Enter new product name: ")
                    products_food[product_index] = new_product_name
                    print(f"Product '{current_name}' updated to '{new_product_name}' successfully.")
                    print(products_food)

                elif category_update == 0:
                    product_menu()
                    break

                else:
                    print("Invalid input. Please try again.")

        elif product_choice == 4:
            while True:
                print("\nDELETE PRODUCT\n")
                category_selection()
                try:
                    category_delete = int(input("\nSelect an option: "))
                except ValueError:
                    print("Invalid input. Please try again.")
                    continue
                if category_delete == 1:
                    hot_menu()
                    try:
                        product_index = int(input("\nEnter product index you wish to delete: "))
                    except ValueError:
                        print("Invalid input. Please try again.")
                        continue
                    if 0 <= product_index < len(products_hot):
                        removed_name = products_hot.pop(product_index)
                        print(f"Product '{removed_name}' deleted successfully.")
                        print(products_hot)
                    else:
                        print("\n INVALID SELECTION: Enter a valid product index")
                
                elif category_delete == 2:
                    cold_menu()
                    try:
                        product_index = int(input("\nEnter product index you wish to delete: "))
                    except ValueError:
                        print("Invalid input. Please try again.")
                        continue
                    if 0 <= product_index < len(products_cold):
                        removed_name = products_cold.pop(product_index)
                        print(f"Product '{removed_name}' deleted successfully.")
                        print(products_cold)
                    else:
                        print("\n INVALID SELECTION: Enter a valid product index")

                elif category_delete == 3:
                    food_menu()
                    try:
                        product_index = int(input("\nEnter product index you wish to delete: "))
                    except ValueError:
                        print("Invalid input. Please try again.")
                        continue
                    if 0 <= product_index < len(products_food):
                        removed_name = products_food.pop(product_index)
                        print(f"Product '{removed_name}' deleted successfully.")
                        print(products_food)
                    else:
                        print("\n INVALID SELECTION: Enter a valid product index")

                elif category_delete == 0:
                    product_menu()
                    break

                else:
                    print("Invalid input. Please try again.")

        elif product_choice == 0:
            employee_menu()

        else:
            print("Invalid input. Please try again.")





