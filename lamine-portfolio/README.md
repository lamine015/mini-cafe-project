# lamine-portfolio

# 🍰 Cake&Co Café Order Management System

Welcome to **Cake&Co**, a Python-based command-line application designed for small cafés or dessert shops to manage products, orders, and couriers. It offers both **customer** and **employee** functionality with persistent data storage via CSV files.

---

## 📦 Features

### 👥 Customer Mode
- View menu items by category.
- Add/remove items from a shopping basket.
- Submit an order with personal information.
- Simple order confirmation flow.

### 👔 Employee Mode
Accessible via a 4-digit passcode (`1234` by default).

- **Product Management**
  - View, add, update, and delete products.
- **Order Management**
  - View all orders, create new ones, update details, delete orders.
- **Courier Management**
  - View courier list, add new couriers, update details, delete couriers.

---

## 🗃 Data Structure & Storage

All data is stored in CSV files to allow persistent updates:

| File Name        | Purpose                     |
|------------------|-----------------------------|
| `products.csv`   | Stores all menu items.      |
| `orders.csv`     | Stores customer orders.     |
| `couriers.csv`   | Stores courier information. |

# Database  

The project now supports PostgreSQL database integration, replacing CSV files for better scalability, consistency and performance. currently only **products** and **couriers** have fully been integrated in to the database.

## Database setup
The app connects to PostgreSQL using environment variables managed via .env. You'll need to set the following in your .env file:

POSTGRES_HOST=local_host
POSTGRES_DB=cakedb
POSTGRES_USER=cakeuser
POSTGRES_PASSWORD=cakepass

Inside the requirements.txt lives the dependacies required to make PostgreSQL interaction `psycopg2` and to load enviroment variables `python-dotenv`.

the app will 
 - Connect to the database
 - Create tables if they dont exist 
 - Load data from CSV into the database
 - prevent duplicate inserts with `ON CONFLICT DO NOTHING`