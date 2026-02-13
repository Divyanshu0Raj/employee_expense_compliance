import pandas as pd
import matplotlib.pyplot as plt
import psycopg2
import json

with open("/home/divyanshu-singh/Desktop/data_science_journey/employee_expense_complience/config/violation_limits.json", "r") as file:
    limits = json.load(file)

try:
    con = psycopg2.connect(
        host="localhost",
        database="employee_expense_complience",
        user="postgres",
        password="div123"

    )
    cur = con.cursor()

    df = pd.read_sql("SELECT * FROM expenses;", con)

    violations = []

    for _, row in df.iterrows():
        for category, limit_value in limits.items():
            if row[category] > limit_value:
                violations.append({
                    "employee_id": row['employee_id'],
                    "category": category,
                    "amount": row[category],
                "limit_value": limit_value,
                "violation_amount": row[category] - limit_value
            })

    violations_df = pd.DataFrame(violations)

    if not violations_df.empty:
        for _, row in violations_df.iterrows():
            cur.execute(
                """
                INSERT INTO policy_violations
                (employee_id, category, amount, limit_value, violation_amount)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    row['employee_id'],
                    row['category'],
                    row['amount'],
                    row['limit_value'],
                    row['violation_amount']
                )
            )
        con.commit()

    violations_df['category'].value_counts().plot(kind='bar')
    plt.title("Policy Violations by Category")
    plt.ylabel("Number of Violations")
    plt.tight_layout()
    plt.savefig("/home/divyanshu-singh/Desktop/data_science_journey/employee_expense_complience/output/violations_by_category.png")
    plt.close()

except Exception as e:
    print("Database connection failed:", e)
    exit()
finally:
    if 'cur' in locals():
        cur.close()
    if 'con' in locals():
        con.close()
