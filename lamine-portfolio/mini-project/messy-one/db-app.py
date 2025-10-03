from dotenv import load_dotenv
import os
import psycopg2 as psy
import csv

load_dotenv()
host_name = os.environ.get("POSTGRES_HOST")
database_name = os.environ.get("POSTGRES_DB")
user_name = os.environ.get("POSTGRES_USER")
user_password = os.environ.get("POSTGRES_PASSWORD")

try:
    with psy.connect(f"""
    host={host_name}
    dbname={database_name}
    user={user_name}
    password={user_password}
    """) as connection:
        with connection.cursor() as cur:
            print("Connected to DB.")
#-----------COURIERS-TABLE-------------
            cur.execute("""
                CREATE TABLE IF NOT EXISTS couriers (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL UNIQUE,
                    phone VARCHAR(20) NOT NULL
                );
            """)

            with open("couriers.csv","r", newline='') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    name = row["name"]
                    phone = row["phone"]

                    cur.execute("""
                        INSERT INTO couriers (name, phone)
                        VALUES (%s, %s)
                        ON CONFLICT (name) DO NOTHING;
                    """, (name, phone))

            print("Couriers inserted successfully")
#---------------PRODUCTS-TABLE------------------------
            cur.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id SERIAL PRIMARY KEY,
                    category VARCHAR(40) NOT NULL,
                    name VARCHAR(50) NOT NULL,
                    price DECIMAL(5,2) NOT NULL,
                    UNIQUE(name, category)
                );    
            """)
            
            with open("products.csv", "r", newline='') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    category = row["Category"].strip().lower()
                    name = row["name"].strip().lower()
                    price = float(row["price"])
            
                    cur.execute("""
                        INSERT INTO products (category, name, price)
                        VALUES (%s, %s, %s)
                        ON CONFLICT (name, category) DO NOTHING;
                    """, (category, name, price))
            
            print("Products inserted successfully.")

            connection.commit()
        
except Exception as ex:
    print("Failed to:", ex)