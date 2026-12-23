
from database import db


def check_broken_references():
    customers = db["customers"]
    orders = db["orders"]

    # Get all existing customer IDs
    customer_ids = set(
        customers.distinct("customer_id")
    )

    # Find orders whose customer does not exist
    broken_orders = []

    for order in orders.find():
        if order.get("customer_id") not in customer_ids:
            broken_orders.append(order)

    print("\n===== DATABASE INTEGRITY REPORT =====")

    if not broken_orders:
        print("No broken references found.")
    else:
        for order in broken_orders:
            print("Broken order found!")
            print("Order ID:", order.get("order_id"))
            print("Missing Customer ID:", order.get("customer_id"))
            print("--------------------------------")

    return broken_orders


if __name__ == "__main__":
    check_broken_references()
