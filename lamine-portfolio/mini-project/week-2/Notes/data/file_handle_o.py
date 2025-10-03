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

save_orders()