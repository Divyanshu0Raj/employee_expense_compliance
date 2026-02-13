# Employee Expense Policy Violation Checker

This project is a Python-based system that checks employee expense data against predefined company limits and identifies policy violations.

The idea behind this project is simple:  
companies need a reliable way to review employee expenses, make sure policies are followed, and keep a record of violations for audit and analysis.

Instead of focusing on UI or machine learning, this project focuses on **correct logic, clear outputs, and audit-friendly reporting**, which is how many real internal tools are built.

---

## What Problem This Solves

Employees submit expenses for food, travel, and accommodation.  
Manually checking every expense against company rules is time-consuming and inconsistent.

This project automates that process by:
- Applying fixed expense limits
- Detecting violations automatically
- Storing violations in separate CSV files
- Generating summary reports for review

---

## How the Project Works

1. The program reads employee expense data from a CSV file.
2. Each row (employee record) is processed one by one.
3. Expense values are compared with predefined limits.
4. If any expense exceeds the allowed limit:
   - A violation record is created
   - The excess amount is calculated
5. All violations are written into dedicated CSV files.
6. Summary reports and a simple visualization are generated.

The outputs can be reviewed by managers or auditors to understand spending behavior and compliance issues.

---

## Project Structure

# Employee Expense Policy Violation Checker

This project is a Python-based system that checks employee expense data against predefined company limits and identifies policy violations.

The idea behind this project is simple:  
companies need a reliable way to review employee expenses, make sure policies are followed, and keep a record of violations for audit and analysis.

Instead of focusing on UI or machine learning, this project focuses on **correct logic, clear outputs, and audit-friendly reporting**, which is how many real internal tools are built.

---

## What Problem This Solves

Employees submit expenses for food, travel, and accommodation.  
Manually checking every expense against company rules is time-consuming and inconsistent.

This project automates that process by:
- Applying fixed expense limits
- Detecting violations automatically
- Storing violations in separate CSV files
- Generating summary reports for review

---

## How the Project Works

1. The program reads employee expense data from a CSV file.
2. Each row (employee record) is processed one by one.
3. Expense values are compared with predefined limits.
4. If any expense exceeds the allowed limit:
   - A violation record is created
   - The excess amount is calculated
5. All violations are written into dedicated CSV files.
6. Summary reports and a simple visualization are generated.

The outputs can be reviewed by managers or auditors to understand spending behavior and compliance issues.

---

## Project Structure

 # Employee Expense Policy Violation Checker

This project is a Python-based system that checks employee expense data against predefined company limits and identifies policy violations.

The idea behind this project is simple:  
companies need a reliable way to review employee expenses, make sure policies are followed, and keep a record of violations for audit and analysis.

Instead of focusing on UI or machine learning, this project focuses on **correct logic, clear outputs, and audit-friendly reporting**, which is how many real internal tools are built.

---

## What Problem This Solves

Employees submit expenses for food, travel, and accommodation.  
Manually checking every expense against company rules is time-consuming and inconsistent.

This project automates that process by:
- Applying fixed expense limits
- Detecting violations automatically
- Storing violations in separate CSV files
- Generating summary reports for review

---

## How the Project Works

1. The program reads employee expense data from a CSV file.
2. Each row (employee record) is processed one by one.
3. Expense values are compared with predefined limits.
4. If any expense exceeds the allowed limit:
   - A violation record is created
   - The excess amount is calculated
5. All violations are written into dedicated CSV files.
6. Summary reports and a simple visualization are generated.

The outputs can be reviewed by managers or auditors to understand spending behavior and compliance issues.

---

## Project Structure

employee-expense-compliance/
│
├── data/
│ └── expenses.csv
│
├── src/
│ └── expense_violation_checker.py
│
├── outputs/
│ ├── policy_violations.csv
│ ├── violation_summary.csv
│ ├── top_violators.csv
│ └── violations_by_category.png
│
├── requirements.txt
└── README.md


---

## Input CSV Explanation

### `expenses.csv`

This file contains the raw expense data submitted by employees.

**Columns explained:**

- `employee_id`  
  A unique identifier for each employee.

- `food_expense`  
  Total food-related expenses claimed by the employee.

- `travel_expense`  
  Expenses related to travel and transportation.

- `resting_expense`  
  Accommodation or lodging expenses.

- `total_expense`  
  The total of all expense categories for that employee.

Each row represents one employee’s expense record.

---

## Output CSV Explanations

### `policy_violations.csv`

This file stores **every individual policy violation** detected by the system.

**Columns:**
- `employee_id` – Employee who violated the policy  
- `category` – Expense category where the violation occurred  
- `amount` – Actual expense amount  
- `limit` – Allowed policy limit  
- `violation_amount` – Amount exceeding the limit  

This file acts as an **audit log**.

---

### `violation_summary.csv`

This file provides **category-level summaries**.

It contains:
- Number of violations per expense category
- Average excess amount
- Maximum excess amount

This helps understand which expense types cause the most policy issues.

---

### `top_violators.csv`

This file lists employees ranked by the number of violations.

It helps identify:
- Frequent violators
- Employees with higher compliance risk

---

### `violations_by_category.png`

A simple bar chart showing how many violations occurred in each expense category.

This gives a quick visual overview for review meetings or reports.

---

## Expense Limits Used

The following rules are applied in the system:

| Expense Type | Limit |
|-------------|-------|
| Food Expense | 700 |
| Travel Expense | 3000 |
| Resting Expense | 2000 |
| Total Expense | 5000 |

These limits are currently defined directly in the code for simplicity.

---

## How to Run the Project

1. Install dependencies:
```bash
pip install -r requirements.txt


Run the script:

python src/expense_violation_checker.py


Check the generated files inside the outputs/ folder.




