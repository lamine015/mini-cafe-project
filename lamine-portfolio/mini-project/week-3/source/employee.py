from products1 import product_menu
from couriers import courier_menu
from orders import order_menu
from main import main_menu

employee_passcode = "1234"

def employee_Access(): 
    while True:
        print("ACCESS RESTRICTION: \n")
        passcode_input = input("Please enter 4-Digit passcode: ")
        if passcode_input == employee_passcode:
            print("\nACCESS GRANTED")
            break
        else:
            print("Invalid passcode: TRY AGAIN\n")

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
