
from datetime import datetime


def generate_report(duplicates, broken_orders, execution_time):
    report_content = []

    report_content.append("=" * 50)
    report_content.append("       DATABASE HEALTH MONITOR REPORT")
    report_content.append("=" * 50)

    report_content.append(
        f"Generated On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )

    report_content.append("\n1. DUPLICATE RECORDS")

    if duplicates:
        for item in duplicates:
            report_content.append(
                f"Duplicate Email: {item['_id']}"
            )
            report_content.append(
                f"Number of Records: {item['count']}"
            )
    else:
        report_content.append("No duplicate records found.")

    report_content.append("\n2. DATABASE INTEGRITY")

    if broken_orders:
        for order in broken_orders:
            report_content.append(
                f"Broken Order ID: {order.get('order_id')}"
            )
            report_content.append(
                f"Missing Customer ID: {order.get('customer_id')}"
            )
    else:
        report_content.append("No integrity issues found.")

    report_content.append("\n3. SLOW QUERY CHECK")
    report_content.append(
        f"Query Execution Time: {execution_time:.6f} seconds"
    )

    if execution_time > 0.1:
        report_content.append("Warning: Slow query detected.")
    else:
        report_content.append("Query execution is within threshold.")

    report_content.append("\n4. FINAL DATABASE STATUS")

    if duplicates or broken_orders:
        report_content.append("STATUS: ISSUES FOUND")
    else:
        report_content.append("STATUS: HEALTHY")

    report_content.append("=" * 50)

    filename = "database_health_report.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("\n".join(report_content))

    print(f"\nHealth report saved successfully: {filename}")
