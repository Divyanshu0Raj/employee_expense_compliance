import pandas as pd
import matplotlib.pyplot as plt


df=pd.read_csv("expenses.csv")

violations = []

for _,row in df.iterrows():
    if row['food_expense'] > 700:
        violations.append({
            "employee_id": row['employee_id'],
            "category": "food_expense",
            "amount": row['food_expense'],
            "limit": 700,
            "violation_amount": row['food_expense'] - 700
        })

    if row['travel_expense'] > 3000:
        violations.append({
            "employee_id": row['employee_id'],
            "category": "travel_expense",
            "amount": row['travel_expense'],
            "limit": 3000,
            "violation_amount": row['travel_expense'] - 3000
        })

    if row['resting_expense'] > 2000:
        violations.append({
            "employee_id": row['employee_id'],
            "category": "resting_expense",
            "amount": row['resting_expense'],
            "limit": 2000,
            "violation_amount": row['resting_expense'] - 2000
        })

    if row['total_expense'] > 5000:
        violations.append({
            "employee_id": row['employee_id'],
            "category": "total_expense",
            "amount": row['total_expense'],
            "limit": 5000,
            "violation_amount": row['total_expense'] - 5000
        })

violations_df = pd.DataFrame(violations)
violations_df.to_csv("policy_violations.csv", index=False)

summary = violations_df.groupby(['category']).agg(
    total_violations=('employee_id', 'count'),
    avg_violation_amount=('violation_amount', 'mean'),
    max_violation_amount=('violation_amount', 'max')
)

summary.to_csv("violation_summary.csv")

violations_df['category'].value_counts().plot(kind='bar')
plt.title("Policy Violations by Category")
plt.ylabel("Number of Violations")
plt.tight_layout()
plt.savefig("violations_by_category.png")
plt.show()
