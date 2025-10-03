menu = {

    "hot drinks": ["Espresso", "Mocha", "Flat white", "Capuccino", "Latte", "Chai"],

    "cold drinks": ["Milkshake", "Smoothie", "Orange Juice", "Coffee Frappe"],

    "pasteries & cakes": ["Cookies", "Croissant", "Lotus Milk Cake", "Choc Fudge Cake", "tiramesu", "Dubai Choc Cake"]

}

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

save_products()