
---

## 📄 Dataset & File Descriptions

### 1️⃣ expenses.csv (Input Dataset)
Contains employee-wise expense data used for analysis and policy validation.

**Columns:**
- `employee_id` – Unique identifier for each employee  
- `food_expense` – Amount spent on food  
- `travel_expense` – Amount spent on travel  
- `resting_expense` – Amount spent on accommodation/rest  
- `total_expense` – Total of food, travel, and resting expenses  

**Purpose:**  
Acts as the primary data source for detecting overspending and policy violations.

---

### 2️⃣ expense_policy.json (Policy Rules)
Defines expense limits and severity levels for different expense categories.

**Includes:**
- Daily and monthly expense limits
- Severity classification (medium / high / critical)

**Purpose:**  
Acts as a configurable rule engine that allows easy modification of company expense policies without changing code.

---

### 3️⃣ policy_violations.csv (Generated Output)
Automatically generated when expenses exceed defined policy limits.

**Columns:**
- `employee_id` – Employee who violated the policy  
- `category` – Expense category violated  
- `amount` – Actual expense amount  
- `limit` – Allowed limit  
- `violation_amount` – Amount exceeding the policy limit  

**Purpose:**  
Provides an audit-ready compliance log for review by finance or management teams.

---

## ⚙️ Key Features
- Employee-wise and category-wise expense analysis
- Rule-based policy enforcement using JSON configuration
- Automated detection of expense policy violations
- Separate audit logging for compliance tracking
- Clean, modular, and extensible project design

---

## ▶️ How to Run the Project

1. Clone the repository
2. Install dependencies:

3. Run the analysis using:
- Jupyter Notebook: `notebooks/expense_intelligence.ipynb`
- OR Python script: `src/main.py`

---

## 📈 Insights Generated
- Identification of high-spending employees
- Expense categories with frequent violations
- Excess spending amounts beyond allowed limits
- Audit-ready compliance reports

---

## 🔮 Future Enhancements
- PostgreSQL database integration
- OCR-based receipt ingestion
- AI-based anomaly detection
- Role-based dashboards for employees and managers
- Web application interface

---

## 👤 Author
**Devu**  
Aspiring Data Scientist  
Focused on building real-world, industry-relevant data and AI systems

