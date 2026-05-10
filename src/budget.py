import pandas as pd


def budget_analysis(df):

    # ======================================
    # MONTHLY BUDGET LIMITS
    # ======================================

    budgets = {
        "Groceries": 6000,
        "Food": 4000,
        "Transport": 3000,
        "Entertainment": 2500,
        "Bills": 7000,
        "Shopping": 8000
    }

    # ======================================
    # CATEGORY-WISE SPENDING
    # ======================================

    category_spending = (
        df.groupby("Category")["Amount"]
        .sum()
    )

    budget_report = []

    for category, limit in budgets.items():

        spent = category_spending.get(category, 0)

        remaining = limit - spent

        status = (
            "Overspending"
            if spent > limit
            else "Within Budget"
        )

        budget_report.append({
            "Category": category,
            "Budget Limit": limit,
            "Spent": spent,
            "Remaining": remaining,
            "Status": status
        })

    budget_df = pd.DataFrame(budget_report)

    # ======================================
    # SAVE REPORT
    # ======================================

    budget_df.to_csv(
        "reports/budget_analysis.csv",
        index=False
    )

    print("\n✅ Budget analysis completed!")

    return budget_df