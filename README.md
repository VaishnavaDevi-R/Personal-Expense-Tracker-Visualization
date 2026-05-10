# 💸 Personal Expense Tracker with Data Visualization

---

# 📌 Project Overview

The **Personal Expense Tracker with Data Visualization** is a Python-based financial analytics project designed to help users track expenses, analyze spending habits, monitor budgets, and generate insightful visual reports.

This project simulates a real-world personal finance management system using:
- CSV-based transaction records
- SQLite database storage
- Financial analytics using Pandas
- Data visualization with Matplotlib
- Interactive Streamlit dashboard
- Automated CSV & Excel report generation

It is designed as an industry-oriented portfolio project for:
- Python Developer roles
- Data Analyst roles
- Business Analyst roles
- Financial Analytics projects
- Automation Engineering portfolios

---

# 🚀 Features

## ✅ Expense Management
- CSV-based expense tracking
- Synthetic financial dataset
- Expense categorization

## ✅ Database Integration
- SQLite database storage
- Automated data insertion
- Persistent transaction management

## ✅ Financial Analytics
- Total spending analysis
- Average daily spending
- Highest spending category
- Monthly trend analysis
- Payment method analysis

## ✅ Budget Monitoring
- Category-wise budget allocation
- Overspending detection
- Budget status reporting

## ✅ Data Visualization
- Category-wise bar chart
- Monthly spending trend
- Payment method pie chart
- Daily spending trend

## ✅ Interactive Dashboard
- Streamlit-based UI
- KPI cards
- Category filters
- Dataset preview
- Downloadable filtered data

## ✅ Automated Reports
- CSV reports
- Excel reports
- Budget analysis reports

---

# 🏗️ Project Architecture

```text
Expense Data (CSV)
        ↓
Data Cleaning & Processing
        ↓
SQLite Database Storage
        ↓
Expense Analysis
        ↓
Budget Analysis
        ↓
Data Visualization
        ↓
Reports & Dashboard
```

---

# 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data analysis |
| NumPy | Numerical operations |
| SQLite | Database management |
| Matplotlib | Data visualization |
| Streamlit | Interactive dashboard |
| OpenPyXL | Excel report generation |

---

# 📂 Folder Structure

```text
Personal-Expense-Tracker-Visualization/
│
├── data/
│   └── expenses.csv
│
├── db/
│   └── expenses.db
│
├── notebooks/
│   └── analysis.ipynb
│
├── src/
│   ├── ingest.py
│   ├── database.py
│   ├── analyze.py
│   ├── budget.py
│   ├── categorize.py
│   ├── plots.py
│   ├── report.py
│   └── app_streamlit.py
│
├── outputs/
│   ├── category_chart.png
│   ├── monthly_trend.png
│   ├── payment_method_pie.png
│   └── daily_spending.png
│
├── reports/
│   ├── cleaned_expenses.csv
│   ├── expense_summary_report.csv
│   ├── category_report.csv
│   ├── monthly_report.csv
│   ├── monthly_report.xlsx
│   └── budget_analysis.csv
│
├── images/
│   ├── dashboard_preview.png
│   ├── category_chart.png
│   ├── monthly_trend.png
│   ├── payment_method_pie.png
│   ├── daily_spending.png
│   ├── terminal_output.png
│   ├── dataset_preview.png
│   ├── budget_analysis.png
│   ├── folder_structure.png
│   └── reports_preview.png
│
├── README.md
├── requirements.txt
├── .gitignore
└── main.py
```

---

# ⚙️ Installation Guide

## 1️⃣ Clone Repository

```bash
git clone https://github.com/VaishnavaDevi-R/Personal-Expense-Tracker-Visualization.git
```

## 2️⃣ Navigate to Project

```bash
cd Personal-Expense-Tracker-Visualization
```

## 3️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Main Project

```bash
python main.py
```

---

# 📊 Run Streamlit Dashboard

```bash
streamlit run src/app_streamlit.py
```

---

# 📈 Generated Outputs

## 📊 Charts

Generated inside `outputs/`

- Category-wise spending chart
- Monthly spending trend
- Payment method distribution
- Daily spending trend

---

## 📄 Reports

Generated inside `reports/`

- Cleaned dataset
- Expense summary report
- Category analysis report
- Monthly report
- Budget analysis
- Excel financial report

---

# 🖼️ Project Screenshots

## 📌 Folder Structure

![Folder Structure](images/folder_structure.png)

---

## 📌 Dashboard

![Dashboard](images/dashboard_perview.png)

---

## 📌 Category-wise Spending

![Category Chart](images/category_chart.png)

---

## 📌 Monthly Spending Trend

![Monthly Trend](images/monthly_trend.png)

---

## 📌 Payment Method Distribution

![Payment Method](images/payment_method_pie.png)

---

## 📌 Daily Spending Trend

![Daily Spending](images/daily_spending.png)

---

## 📌 Budget Analysis

![Budget Analysis](images/budget_analysis.png)

---

## 📌 Terminal Output

![Terminal Output](images/terminal_output.png)

---

# 📊 Sample Insights

- Shopping category had the highest spending
- UPI was the most used payment method
- Monthly expenses increased significantly
- Budget overspending detected in Shopping and Groceries
- Daily spending patterns highlighted spending spikes

---

# 📘 Jupyter Notebook Analysis

The project also includes:

```text
notebooks/analysis.ipynb
```

This notebook demonstrates:
- Exploratory Data Analysis (EDA)
- Data Cleaning
- Financial Analytics
- Data Visualization
- Trend Analysis

---

# 🎯 Industry Relevance

This project demonstrates real-world concepts used in:
- FinTech applications
- Expense management systems
- Personal finance platforms
- Financial analytics dashboards
- Business intelligence systems

---

# 🧠 Learning Outcomes

Through this project, I learned:
- Data cleaning using Pandas
- SQLite database integration
- Financial analytics workflows
- Data visualization techniques
- Dashboard development using Streamlit
- Automated report generation
- GitHub project structuring
- Portfolio project documentation

---

# 💼 Resume Value

This project showcases:
- Python Development
- Data Analysis
- Financial Analytics
- Dashboard Development
- Database Management
- Automation Skills

---

# 🔮 Future Enhancements

- AI-based expense categorization
- OCR receipt scanning
- Multi-user authentication
- Real-time bank API integration
- Budget alerts via email/SMS
- Predictive expense forecasting
- Advanced analytics dashboard

---

# 👩‍💻 Author

**VAISHNAVA DEVI**

---

# ⭐ Support

If you like this project:
- Star the repository
- Fork the repository
- Share feedback
- Connect on GitHub