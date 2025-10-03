menu_dict = {

    "hot drinks": ["Espresso", "Mocha", "Flat white", "Capuccino", "Latte", "Chai"],

    "cold drinks": ["Milkshake", "Smoothie", "Orange Juice", "Coffee Frappe"],

    "pasteries & cakes": ["Cookies", "Croissant", "Lotus Milk Cake", "Choc Fudge Cake", "tiramesu", "Dubai Choc Cake"]

}


order = {}

def order_menu():
    print("ORDER OPTIONS\n")
    print("1- Add item")
    print("2- Remove item")
    print("3- View ORDER")
    print("0- Complete ORDER")

    option = int(input("Choose an option: "))

    while option != 0:
        if option == 1:
            item = input("Enter an item: ")
            quantity = int(input("Enter quantity: "))
            order[item] = quantity
            print(f"\nSuccesfully added to order.")
            #add code if item not found in dict


        elif option == 2:
            item = input("Enter an item: ")
            del(order[item])

        elif option == 3:
            if not order:
                return
            print("EMPTY")
            for item in order:
                print(item, ":", order[item])

        elif option != 0:
            print("invalid option, please try again")
        option = int(input("\nChoose an option: "))

    else:
        print("ORDER IN PREPERATION")

        


def order_info():
   

    first_name = input("Please enter your first name: ")
    last_name = input("\nPlease enter your last name: ")
    full_name = (f"\nWelcome {first_name} {last_name}")
    print(full_name)
    user_address = input("\nPlease enter your adress: ")
    phone_number = input("\nPlease enter UK phone number: ")
    order_status = "\nPreparing!"
    order = {
    "customer_name": full_name,
    "customer_address": user_address,
    "customer_phone": phone_number,
    "status": order_status
    }
    for x in order.items():
        print(*x)
        
    # user_order_info.append(order)
    # print(order)

order_menu()
order_info()