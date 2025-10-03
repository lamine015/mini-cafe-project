from customer import customer_menu
from employee import employee_Access, employee_menu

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

if __name__ == "__main__":
    main_menu()