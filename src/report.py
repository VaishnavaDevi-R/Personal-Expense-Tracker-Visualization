import pandas as pd


def generate_reports(df, results):

    # ======================================
    # CLEANED DATASET CSV
    # ======================================

    df.to_csv(
        "reports/cleaned_expenses.csv",
        index=False
    )

    # ======================================
    # SUMMARY REPORT CSV
    # ======================================

    summary_df = pd.DataFrame({
        "Metric": list(results.keys()),
        "Value": list(results.values())
    })

    summary_df.to_csv(
        "reports/expense_summary_report.csv",
        index=False
    )

    # ======================================
    # CATEGORY REPORT
    # ======================================

    category_report = (
        df.groupby("Category")["Amount"]
        .sum()
        .reset_index()
    )

    category_report.to_csv(
        "reports/category_report.csv",
        index=False
    )

    # ======================================
    # MONTHLY REPORT
    # ======================================

    monthly_report = (
        df.groupby(
            df["Date"].dt.strftime("%B")
        )["Amount"]
        .sum()
        .reset_index()
    )

    monthly_report.columns = [
        "Month",
        "Total Spending"
    ]

    monthly_report.to_csv(
        "reports/monthly_report.csv",
        index=False
    )

    # ======================================
    # EXCEL REPORT
    # ======================================

    with pd.ExcelWriter(
        "reports/monthly_report.xlsx",
        engine="openpyxl"
    ) as writer:

        df.to_excel(
            writer,
            sheet_name="Expenses",
            index=False
        )

        summary_df.to_excel(
            writer,
            sheet_name="Summary",
            index=False
        )

        category_report.to_excel(
            writer,
            sheet_name="Category Analysis",
            index=False
        )

        monthly_report.to_excel(
            writer,
            sheet_name="Monthly Spending",
            index=False
        )

    print("\n✅ Reports generated successfully!")