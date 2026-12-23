
import time
from database import db


SLOW_QUERY_THRESHOLD = 0.1  # seconds


def check_slow_query():
    customers = db["customers"]

    print("\n===== SLOW QUERY REPORT =====")

    start_time = time.perf_counter()

    # Example query: search customers by email
    list(customers.find({"email": "rahul@gmail.com"}))

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    print(f"Query execution time: {execution_time:.6f} seconds")

    if execution_time > SLOW_QUERY_THRESHOLD:
        print("WARNING: Slow query detected!")
    else:
        print("Query execution is within the threshold.")

    return execution_time


if __name__ == "__main__":
    check_slow_query()
