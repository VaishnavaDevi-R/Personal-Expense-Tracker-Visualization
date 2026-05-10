def analyze_expenses(df):

    # ======================================
    # TOTAL SPENDING
    # ======================================

    total_spending = df["Amount"].sum()

    # ======================================
    # CATEGORY-WISE SPENDING
    # ======================================

    category_spending = (
        df.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    # ======================================
    # MONTHLY SPENDING
    # ======================================

    monthly_spending = (
        df.groupby(df["Date"].dt.strftime("%B"))["Amount"]
        .sum()
    )

    # ======================================
    # PAYMENT METHOD ANALYSIS
    # ======================================

    payment_method_analysis = (
        df.groupby("Payment_Method")["Amount"]
        .sum()
    )

    # ======================================
    # DAILY SPENDING
    # ======================================

    daily_spending = (
        df.groupby(df["Date"].dt.date)["Amount"]
        .sum()
    )

    average_daily_spending = round(
        daily_spending.mean(),
        2
    )

    # ======================================
    # HIGHEST CATEGORY
    # ======================================

    highest_spending_category = (
        category_spending.idxmax()
    )

    # ======================================
    # HIGHEST & LOWEST EXPENSE
    # ======================================

    highest_expense = df["Amount"].max()

    lowest_expense = df["Amount"].min()

    results = {
        "Total Spending": round(total_spending, 2),
        "Average Daily Spending": average_daily_spending,
        "Highest Spending Category": highest_spending_category,
        "Highest Expense": highest_expense,
        "Lowest Expense": lowest_expense,
        "Category-wise Spending": category_spending.to_dict(),
        "Monthly Spending": monthly_spending.to_dict(),
        "Payment Method Analysis": payment_method_analysis.to_dict()
    }

    return results