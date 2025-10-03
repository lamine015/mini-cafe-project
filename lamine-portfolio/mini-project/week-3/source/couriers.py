
menu = {

    "hot drinks": ["Espresso", "Mocha", "Flat white", "Capuccino", "Latte", "Chai"],

    "cold drinks": ["Milkshake", "Smoothie", "Orange Juice", "Coffee Frappe"],

    "pasteries & cakes": ["Cookies", "Croissant", "Lotus Milk Cake", "Choc Fudge Cake", "tiramesu", "Dubai Choc Cake"]

}
all_products = [products for products in menu.values()]
#couriers = [{"name": "JustEat", "phone": "02079460958"}, {"name": "UberEats", "phone": "01618501234"}, {"name": "Deliveroo", "phone": "08001111111"}, {"name": "getir", "phone": "08445678910"}, {"name": "gopuff", "phone": "07912345678"}, {"name": "zip", "phone": "09001234567"}, {"name": "bolt", "phone": "02077777777"}]


def courier_list():
    for index, courier in enumerate(couriers):
        print(f"{index}- {courier['name']} ¬ {courier['phone']}")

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