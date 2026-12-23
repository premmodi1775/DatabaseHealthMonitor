from report import generate_report
from database import test_connection
from duplicate_check import check_duplicate_emails
from integrity_check import check_broken_references
from slow_query import check_slow_query


def main():
    print("=" * 50)
    print("          DATABASE HEALTH MONITOR")
    print("=" * 50)

    # Step 1: Check database connection
    if not test_connection():
        print("Cannot continue without database connection.")
        return

    # Step 2: Check duplicate records
    duplicates = check_duplicate_emails()

    # Step 3: Check database integrity
    broken_orders = check_broken_references()

    # Step 4: Check slow queries
    execution_time = check_slow_query()

    # Final summary
    print("\n" + "=" * 50)
    print("             HEALTH SUMMARY")
    print("=" * 50)

    print("Duplicate groups found:", len(duplicates))
    print("Broken references found:", len(broken_orders))
    print(f"Query execution time: {execution_time:.6f} seconds")

    if duplicates or broken_orders:
        print("Database Status: ISSUES FOUND")
    else:
        print("Database Status: HEALTHY")

    print("=" * 50)
    
    generate_report(
        duplicates,
        broken_orders,
        execution_time
    )


if __name__ == "__main__":
    main()
