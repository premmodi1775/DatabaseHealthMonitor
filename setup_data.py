from database import db, test_connection

if not test_connection():
    raise SystemExit("Please check your MongoDB connection.")

customers = db["customers"]
orders = db["orders"]

# Clear old sample data
customers.delete_many({})
orders.delete_many({})

# Insert sample customers
customers.insert_many([
    {"customer_id": 1, "name": "Rahul", "email": "rahul@gmail.com"},
    {"customer_id": 2, "name": "Priya", "email": "priya@gmail.com"},
    {"customer_id": 3, "name": "Amit", "email": "rahul@gmail.com"}
])

# Insert sample orders
orders.insert_many([
    {"order_id": 101, "customer_id": 1, "amount": 500},
    {"order_id": 102, "customer_id": 2, "amount": 800},
    {"order_id": 103, "customer_id": 999, "amount": 300}
])

print("Sample data inserted successfully!")