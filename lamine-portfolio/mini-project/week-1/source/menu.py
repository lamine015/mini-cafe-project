
products_hot = ["Espresso", "Mocha", "Flat white", "Capuccino", "Latte", "Chai"]
products_cold = ["Milkshake", "Smoothie", "Orange Juice", "Coffee Frappe"]
products_food = ["Cookies", "Croissant", "Lotus Milk Cake", "Choc Fudge Cake", "tiramesu", "Dubai Choc Cake"]
couriers = ["JustEat", "UberEats", "Deliveroo", "getir", "gopuff"]
employee_passcode = "1234"

orders = [
    {"Order ID": 1, "Customer name": "Mohamed Lamine", "Customer address": "Holloway Road, LONDON", "Customer phone": "07912345678", "Status": "Out for delivery"},
    {"Order ID": 2, "Customer name": "John Jones", "Customer address": "Main Street, LONDON", "Customer phone": "07987654321", "Status": "preparing"}
]

customer_data = {
    "Full Name": "",
    "Phone": "",
    "Email": "",
    "address": "" 
}
basket = {}
menu = {
    "hot drinks": ["Espresso", "Mocha", "Flat white", "Capuccino", "Latte", "Chai"],

    "cold drinks": ["Milkshake", "Smoothie", "Orange Juice", "Coffee Frappe"],

    "pasteries & cakes": ["Cookies", "Croissant", "Lotus Milk Cake", "Choc Fudge Cake", "tiramesu", "Dubai Choc Cake"]

}



def main_menu(): #Main Loop
    while True:
        print("\nCAKE&CO")
        print("MAIN MENU: ")
        print("1- Customer")
        print("2- Employee")
        print("0- Exit Cake&Co'\n")
        try:
            user_choice = int(input("Select an option: "))
        except ValueError:
            print("Invalid input. Please enter a valid number from list. ") 
            continue   
        if user_choice == 1:
            customer_menu()
    
        elif user_choice == 2:
            employee_Access()
            employee_menu()
           
        elif user_choice == 0:
            print("Exiting Cake&Co', see you soon!\n")
            quit()
            break

        else:
            print("Invalid input. Please enter valid option from list.\n")
        
def employee_Access(): 
    while True:
        print("ACCESS RESTRICTION: \n")
        passcode_input = input("Please enter 4-Digit passcode: ")
        if passcode_input == employee_passcode:
            print("\nACCESS GRANTED")
            break
        else:
            print("Invalid passcode: TRY AGAIN\n")
                            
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
        print(f"{category}:")
        for index, item in enumerate(items, start=1):
            print(f" {index}- {item}")
        print("=" * 20)
  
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
        if item_name in items:
            return True
    return False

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

def customer_info():
    print("Please provide your information to complete your order.")

    name = input("Full name: ").strip()
    phone = input("Phone number: ").strip()
    while not phone.isdigit():
        phone = input("INVALID. Enter only digits!: ").strip()
    address = input("Address: ")
    email = input("Email: ")

    return {
        "Full Name": name,
        "Phone": phone,
        "Email": email,
        "address": address

    }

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
            customer_info()
            print("\nSit tight! Your order is in preparation and be with you shortly. ")
            print("Thank you for your order\n")
            quit()
            break

        elif option == 0:
            customer_menu()

        else:
            print("Invalid input. Please choose valid option from list.\n")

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

def category_selection():
    print("Select a category: \n")
    print("1- HOT DRINKS")
    print("2- COLD DRINKS")
    print("3- PASTERIES & CAKE")
    print("0- Return to Main menu")

def courier_list():
    for index in range(0,len(couriers)):
        print(f"{index}- {couriers[index]}")

def employee_menu():
    while True:
        print("\n1- Product menu")
        print("2- Order Menu")
        print("3- Courier menu")
        print("0- EXIT\n")
        try:
            employee_choice = int(input("Select an option: "))
        except ValueError:
            print("Invalid input. Please enter a valid number from list. ") 
            continue
        if employee_choice == 1:
                product_menu()

        elif employee_choice == 2:
            order_menu()

        elif employee_choice == 3:
            courier_menu()

        elif employee_choice == 0:
            main_menu()

        else:
            print("Invalid input. Please enter valid option from list.\n")
        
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
            
def order_menu():
    while True:
        print("\nOrder menu options: \n")
        print("1- View all orders")
        print("2- Create new order")
        print("3- Update order details")
        print("4- Delete order")
        print("0- Return to main menu\n")
        try:
            order_choice = int(input("Select an option: "))
        except ValueError:
            print("Invalid input. Please try again.")
            continue
        if order_choice == 1:
            for order in orders:
                print(f"Order ID: {order["Order ID"]}")
                print(f"Customer name: {order["Customer name"]}")
                print(f"Customer address: {order["Customer address"]}")
                print(f"Customer phone: {order["Customer phone"]}")
                print(f"Status: {order["Status"]}")
                try:
                    return_menu = int(input("\nPress 0 to return: "))
                except ValueError:
                    print("Invalid input. Please try again.")
                    continue
                if return_menu == 0:
                    order_menu()
                    break
                else:
                    print("Invalid input, press 0 to return.")
        

        elif order_choice == 2:
            try:
                order_ID = int(input("Enter new order ID: "))
            except ValueError:
                print("Invalid input. Must be numbers.")
                continue
            first_name = input("Please enter customer first name: ")
            last_name = input("\nPlease enter customer last name: ")
            full_name = (f"{first_name} {last_name}")
            user_address = input("\nPlease enter your adress: ")
            phone_number = input("\nPlease enter UK phone number: ")
            order_status = input("Update order status: ")
            new_order = {
            "Order ID": order_ID,
            "Customer name": full_name,
            "Customer address": user_address, 
            "Customer phone": phone_number,
            "Status": order_status
            }

            orders.append(new_order)
            for order in orders:
                print(f"Order ID: {order["Order ID"]}")
                print(f"Customer name: {order["Customer name"]}")
                print(f"Customer address: {order["Customer address"]}")
                print(f"Customer phone: {order["Customer phone"]}")
                print(f"Status: {order["Status"]}")
                
            print("\nOrder successfully added\n")   # print(*x)
            try:
                return_menu = int(input("\nPress 0 to return: "))
            except ValueError:
                print("Invalid input. Please try again.")
                continue
            if return_menu == 0:
                order_menu()
                break
            else:
                print("Invalid input, press 0 to return.")
                

        elif order_choice == 3:
            while True:
                print("\nUPDATE ORDER\n")
                try:
                    order_ID = int(input("Enter the order ID to update or press 0 to return: "))
                except ValueError:
                    print("invalid input. Please enter a NUMBER!")
                if order_ID == 0:
                    print("\nBack to previous menu. ")
                    order_menu()
                    break
                    

                for order in orders:
                    if order["Order ID"] == order_ID:
                        details = input("Which detail would you like to update: ")
                        if details in order:
                            new_detail = input(f"Enter new details for {details}: ")
                            order[details] = new_detail
                            print("Order succesfully updated: ", order)
                        else:
                            print("Invalid Input")
                        
                else:
                    print("Order not found.")

        elif order_choice == 4:
            print("\nDELETE ORDER\n")
            try:
                order_ID = int(input("Enter Order ID you wish to delete or press 0 to return: "))        
            except ValueError:
                print("Invalid input. Please try again.")
                continue
            if order_ID == 0:
                print("Back to previeous menu")
                order_menu()
            for x, order in enumerate(orders):
                if order["Order ID"] == order_ID:
                    del orders[x]
                    print("Order deleted successfully")
                    break

            else:
                print("Order ID not found")

        elif order_choice == 0:
            employee_menu()

        else:
            print("Invalid input. Please try again.")

def courier_menu():
    while True:
        print("\nCourier Menu options\n")
        print("1- View All Couriers")
        print("2- Add new Courier")
        print("3- Update courier")
        print("4- Delete courier")
        print("0- Return to Main menu\n")
        try:
            courier_choice = int(input("Select an option: "))
        except ValueError:
            print("Invalid input. Please try again.")
            continue
        if courier_choice == 1:
            print("\nVIEW ALL COURIERS\n")
            courier_list()
            try:
                return_menu = int(input("\nPress 0 to return: "))
            except ValueError:
                print("Invalid input. Please try again.")
                if return_menu == 0:
                    courier_menu()
                    break
                else:
                    print("Invalid input, press 0 to return.")

        elif courier_choice == 2:
            print("\nADD NEW COURIER\n")
            courier_list()
            new_courier = input("\nAdd new COURIER: ")
            couriers.append(new_courier)
            print(f"COURIER successfully added {couriers}")

        elif courier_choice == 3:
            print("\nUPDATE COURIER\n")
            courier_list()
            try:
                courier_index = int(input("Enter product index: "))
            except ValueError:
                print("Invalid input. Please try again.")
                continue
            if 0 <= courier_index < len(couriers):
                    current_name = couriers[courier_index]
                    print(f"Currently selected: {current_name}")
            new_courier_name = input("Enter new product name: ")
            couriers[courier_index] = new_courier_name
            print(f"Product '{current_name}' updated to '{new_courier_name}' successfully.")
            print(couriers)

        elif courier_choice == 4:
            print("\nDELETE COURIER\n")
            courier_list()
            try:
                courier_index = int(input("\nEnter courier index you wish to delete: "))
            except ValueError:
                print("Invalid input. Please try again.")
                continue
            if 0 <= courier_index < len(couriers):
                removed_name = couriers.pop(courier_index)
                print(f"Product '{removed_name}' deleted successfully.")
                print(couriers)

        elif courier_choice == 0:
            employee_menu()

        else:
            print("Invalid input. Please try again.")
main_menu()#start the programme
