
from database import db


def check_duplicate_emails():
    customers = db["customers"]

    pipeline = [
        {
            "$group": {
                "_id": "$email",
                "count": {"$sum": 1},
                "customer_names": {"$push": "$name"}
            }
        },
        {
            "$match": {
                "count": {"$gt": 1}
            }
        }
    ]

    duplicates = list(customers.aggregate(pipeline))

    print("\n===== DUPLICATE RECORD REPORT =====")

    if not duplicates:
        print("No duplicate email addresses found.")
    else:
        for item in duplicates:
            print("Duplicate email:", item["_id"])
            print("Number of records:", item["count"])
            print("Customer names:", item["customer_names"])
            print("--------------------------------")

    return duplicates


if __name__ == "__main__":
    check_duplicate_emails()
