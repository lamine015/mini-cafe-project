from employee import employee_menu
orders = [
    {"Order ID": 1, "Customer name": "Mohamed Lamine", "Customer address": "Holloway Road, LONDON", "Customer phone": "07912345678", "Status": "Out for delivery"},
    {"Order ID": 2, "Customer name": "John Jones", "Customer address": "Main Street, LONDON", "Customer phone": "07987654321", "Status": "preparing"}
]

customer_order = []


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