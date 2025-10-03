
couriers = ["JustEat", "UberEats", "Deliveroo", "getir", "gopuff"]
courier_file = "couriers.txt"
courier_data = courier_file
def load_data(filename):
    try:
        with open(filename, 'r') as file:
            return [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        return []
    
menu = {

    "hot drinks": ["Espresso", "Mocha", "Flat white", "Capuccino", "Latte", "Chai"],

    "cold drinks": ["Milkshake", "Smoothie", "Orange Juice", "Coffee Frappe"],

    "pasteries & cakes": ["Cookies", "Croissant", "Lotus Milk Cake", "Choc Fudge Cake", "tiramesu", "Dubai Choc Cake"]

}    

orders = [
    {"Order ID": 1, "Customer name": "Mohamed Lamine", "Customer address": "Holloway Road, LONDON", "Customer phone": "07912345678", "Status": "Out for delivery"},
    {"Order ID": 2, "Customer name": "John Jones", "Customer address": "Main Street, LONDON", "Customer phone": "07987654321", "Status": "preparing"}
]

def save_orders():
    try:
        with open("orders.txt", "w") as file_handle:
            for order in orders:
                file_handle.write("===ORDER===\n")
                for key, value in order.items():
                    file_handle.write(f"{key}: {value}\n")
                file_handle.write("\n")

        print("Orders File saved successfully. ")

    except Exception as whoops:
        print(f"Problem saving file: {whoops}")

def save_couriers():
    try:
        with open("couriers.txt", 'w') as file_handle:
            for courier in couriers :
                file_handle.write(courier + '\n')

        print("courier File saved successfully")

    except Exception as whoops:
        print(f"Problem saving file: {whoops}")

#save_couriers()

def save_products():
    try:
        with open("products.txt", 'w') as file_handle:
            for category, items in menu.items():
                file_handle.write(f"{category.title()}:\n")
                for item in items:
                    file_handle.write(f" - {item}\n")
                file_handle.write("\n")

        print("Product File saved successfully. ")

    except Exception as whoops:
        print(f"Problem saving file: {whoops}")
