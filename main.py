from src.ingest import load_expense_data
from src.database import create_database, insert_expenses
from src.analyze import analyze_expenses
from src.budget import budget_analysis
from src.plots import generate_visualizations
from src.report import generate_reports


def main():

    print("\n========== PERSONAL EXPENSE TRACKER ==========\n")

    # ==========================================
    # CREATE DATABASE
    # ==========================================

    create_database()

    # ==========================================
    # LOAD DATASET
    # ==========================================

    df = load_expense_data("data/expenses.csv")

    print("✅ Expense dataset loaded successfully!")

    # ==========================================
    # INSERT INTO DATABASE
    # ==========================================

    insert_expenses(df)

    print("✅ Expense data stored in SQLite database!")

    # ==========================================
    # EXPENSE ANALYSIS
    # ==========================================

    results = analyze_expenses(df)

    print("\n========== EXPENSE ANALYSIS ==========\n")

    for key, value in results.items():
        print(f"{key}: {value}")

    # ==========================================
    # BUDGET ANALYSIS
    # ==========================================

    budget_results = budget_analysis(df)

    print("\n========== BUDGET ANALYSIS ==========\n")

    print(budget_results)

    # ==========================================
    # GENERATE CHARTS
    # ==========================================

    generate_visualizations(df)

    # ==========================================
    # GENERATE REPORTS
    # ==========================================

    generate_reports(df, results)

    print("\n✅ Charts generated in outputs/")
    print("✅ Reports generated in reports/")
    print("✅ Project executed successfully!")


if __name__ == "__main__":
    main()