import csv


#--------------------ORDERS---------------------
order_file = "orders.csv"


def save_orders_csv():
    try:
        with open(order_file, mode='w', newline='') as file:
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
        with open(order_file, mode='r', newline='') as file:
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
products_filename = "products.csv"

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
#------------------------COURIERS------------------------
courier_file = "couriers.csv"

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

def save_all_data():
    save_couriers_csv()
    save_orders_csv()
    save_products_csv()

load_all_data()
save_all_data()