import csv
# products_hot = ["Espresso", "Mocha", "Flat white", "Capuccino", "Latte", "Chai"]
# products_cold = ["Milkshake", "Smoothie", "Orange Juice", "Coffee Frappe"]
# products_food = ["Cookies", "Croissant", "Lotus Milk Cake", "Choc Fudge Cake", "tiramesu", "Dubai Choc Cake"]
employee_passcode = "1234"

# orders = [
#     {"Order ID": 1, "Customer name": "Mohamed Lamine", "Customer address": "Holloway Road, LONDON", "Customer phone": "07912345678", "Status": "Out for delivery"},
#     {"Order ID": 2, "Customer name": "John Jones", "Customer address": "Main Street, LONDON", "Customer phone": "07987654321", "Status": "preparing"}
# ]

customer_data = {
    "Full Name": "",
    "Phone": "",
    "Email": "",
    "Address": "" 
}
basket = {}
menu = {
    "hot drinks": [{"name": "Espresso", "price": 2.5}, {"name": "Mocha", "price": 3.3}, {"name": "Flat white", "price": 3.2}, {"name": "Capuccino", "price": 4.1}, {"name": "Latte", "price": 3.7}, {"name": "Chai", "price": 2.8}],

    "cold drinks": [{"name": "Milkshake", "price": 4.7}, {"name": "Smoothie", "price": 4.7}, {"name": "Orange Juice", "price": 3.5}, {"name": "Coffee Frappe", "price": 3.9}],

    "pasteries & cakes": [{"name": "Cookies", "price": 1.3}, {"name": "Croissant", "price": 2.1}, {"name": "Lotus Milk Cake", "price": 3.7}, {"name": "Choc Fudge Cake", "price": 4.1}, {"name": "tiramesu", "price": 3.9}, {"name": "Dubai Choc Cake", "price": 4.5}]
}

#couriers = [{"name": "JustEat", "phone": "02079460958"}, {"name": "UberEats", "phone": "01618501234"}, {"name": "Deliveroo", "phone": "08001111111"}, {"name": "getir", "phone": "08445678910"}, {"name": "gopuff", "phone": "07912345678"}, {"name": "zip", "phone": "09001234567"}, {"name": "bolt", "phone": "02077777777"}]

category_map = {
    1: "hot drinks",
    2: "cold drinks",
    3: "pasteries & cakes"
}#for user selection into category

courier_file = "couriers.csv"
product_file = "products.csv"
orders_file = "orders.csv"
#--------------------------------ORDERS------------------------
def save_orders_csv():
    try:
        with open(orders_file, mode='w', newline='') as file:
            fieldnames = ["Order ID", "Customer name", "Customer address", "Customer phone", "Status"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for order in orders:
                writer.writerow(order)
        print("Orders saved successfully to CSV.")
    except Exception as e:
        print(f"Error saving orders: {e}")

def load_orders_csv():
    
    try:
        with open(orders_file, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            orders.clear()
            for row in reader:
                row["Order ID"] = int(row["Order ID"])  # convert to int
                orders.append(row)
        print("Orders loaded successfully.")
    except FileNotFoundError:
        print("Orders file not found, starting with default orders.")
    except Exception as e:
        print(f"Error loading orders: {e}")
    
#-------------------------------PRODUCTS------------------------

def save_products_csv():
    try:
        with open(product_file, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Category", "name", "price"])
            for category, items in menu.items():
                for item in items:
                    writer.writerow([category, item["name"], item["price"]])
        print("Products saved successfully.")
    except Exception as whoops:
        print(f"Error saving products: {whoops}")

def load_products_csv():
    try:
        with open(product_file, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            menu.clear()
            for row in reader:
                category = row["Category"]
                item = row["name"]
                cost = float(row["price"])
                menu.setdefault(category, []).append({"name": item, "price": cost})
        print("Products loaded successfully.")
    except FileNotFoundError:
        print("Products file not found, using default menu.")
    except Exception as e:
        print(f"Error loading products: {e}")
#--------------------------------COURIERS------------------------



def save_couriers_csv():
    try:
        with open(courier_file, mode='w', newline='') as csvfile:
            fieldnames = ["name", "phone"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for courier in couriers:
                writer.writerow(courier)
        print("Couriers saved to CSV.")
    except Exception as e:
        print(f"Problem saving couriers: {e}")

def load_couriers_csv():
    try:
        with open(courier_file, mode='r', newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            return [{"name": row["name"], "phone": row["phone"]} for row in reader if row]
        print("Couriers loaded successfully.")
    except FileNotFoundError:
        return []

def load_all_data():
    load_couriers_csv()
    load_orders_csv()
    load_products_csv()

couriers = load_couriers_csv()

def save_all_data():
    save_couriers_csv()
    save_orders_csv()
    save_products_csv()

def display_category(category_key):
    items = menu.get(category_key)
    if not items:
        print(f"No items in '{category_key}'.")
        return
    
    print(f"\n{category_key.upper()} MENU")
    for idx, item in enumerate(items):
        print(f"{idx} - {item['name']} — £{item['price']:.2f}")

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
    while not (phone.isdigit() and len(phone) in [10, 11]):
        phone = input("INVALID. Enter a valid UK phone number (10 or 11 digits, digits only): ").strip()
    address = input("address: ")

    return {
        "Full Name": name,
        "Phone": phone,
        "Address": address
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

def hot_menu():
    print("\nHOT DRINKS MENU\n")
    hot_items = menu.get("hot drinks")
    for index, item, in enumerate(hot_items):
        print(f"{index}- {item["name"]} - £{item["price"]:.2f}")

def cold_menu():
    print("\nCOLD DRINKS MENU\n")
    for index, item in enumerate(menu["cold drinks"]):
        print(f"{index}- {item["name"]} - £{item["price"]:.2f}")

def food_menu():
    print("\nPASTRIES & CAKES MENU\n")
    for index, item in enumerate(menu["pasteries & cakes"]):
        print(f"{index}- {item["name"]} - £{item["price"]:.2f}")

def category_selection():
    print("Select a category: \n")
    print("1- HOT DRINKS")
    print("2- COLD DRINKS")
    print("3- PASTERIES & CAKE")
    print("0- Return to Main menu")

def courier_list():
    for index, courier in enumerate(couriers):
        print(f"{index}- {courier['name']} ¬ {courier['phone']}")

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
                print("=" * 30)
            while True:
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
            order_ID = len(orders) + 1
            first_name = input("Please enter customer first name: ")
            last_name = input("\nPlease enter customer last name: ")
            full_name = (f"{first_name} {last_name}")
            user_address = input("\nPlease enter customer adress: ")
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
                        print("\nWhich detail would you like to update?")
                        print("1- Customer name")
                        print("2- Customer address")
                        print("3- Customer phone")
                        print("4- Status")
                        print("0- Cancel update")
                        
                        try:
                            choice = int(input("Select an option: "))
                        except ValueError:
                            print("Please enter a number from the list.")
                            continue

                        if choice == 1:
                            order["Customer name"] = input("Enter new customer name: ")
                        elif choice == 2:
                            order["Customer address"] = input("Enter new address: ")
                        elif choice == 3:
                            phone = input("Enter new phone number: ")
                            while not (phone.isdigit() and len(phone) in [10, 11]):
                                phone = input("INVALID. Enter a valid UK phone number: ")
                            order["Customer phone"] = phone
                        elif choice == 4:
                            order["Status"] = input("Enter new status (e.g., preparing, out for delivery, delivered): ")
                        elif choice == 0:
                            print("Update cancelled.")
                            break
                        else:
                            print("Invalid choice.")
                            continue

                        print("Order updated successfully.")
                        break
                        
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
            save_orders_csv()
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
            new_courier = input("\nAdd new COURIER: ").strip()
            new_courier_phone = input("\nEnter courier phone number: ").strip()
            couriers.append({"name": new_courier, "phone": new_courier_phone})
            print(f"COURIER successfully added {couriers}")

        elif courier_choice == 3:
            print("\nUPDATE COURIER\n")
            courier_list()
            try:
                courier_index = int(input("Enter Courier index: "))
                if 0 <= courier_index < len(couriers):
                    current_name = couriers[courier_index]["name"]
                    print(f"Currently selected: {current_name}")
                    new_courier_name = input("Enter new Courier name: ").strip()
                    new_courier_phone = input("Enter new Courier phone number: ").strip()
                    couriers[courier_index] = {"name": new_courier_name, "phone": new_courier_phone}
                    print(f"Courier '{current_name}' updated to '{new_courier_name}' successfully.")
                else:
                    print("Invalid index. Please select a valid courier.")
            except ValueError:
                print("Invalid input. Please try again.")
                continue
            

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
            save_couriers_csv()
            employee_menu()

        else:
            print("Invalid input. Please try again.")
# -------------------------------MAIN------------------------
# Load initial data
orders = []
#load_orders_csv()
load_all_data()
main_menu()
