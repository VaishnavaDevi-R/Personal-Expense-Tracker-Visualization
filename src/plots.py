import matplotlib.pyplot as plt


def generate_visualizations(df):

    # ======================================
    # CATEGORY-WISE BAR CHART
    # ======================================

    category_spending = (
        df.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(10, 6))

    category_spending.plot(kind="bar")

    plt.title("Category-wise Spending")
    plt.xlabel("Category")
    plt.ylabel("Amount")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("outputs/category_chart.png")

    plt.close()

    # ======================================
    # MONTHLY SPENDING LINE CHART
    # ======================================

    monthly_spending = (
        df.groupby(df["Date"].dt.strftime("%B"))["Amount"]
        .sum()
    )

    plt.figure(figsize=(10, 6))

    monthly_spending.plot(
        kind="line",
        marker="o"
    )

    plt.title("Monthly Spending Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount")

    plt.tight_layout()

    plt.savefig("outputs/monthly_trend.png")

    plt.close()

    # ======================================
    # PAYMENT METHOD PIE CHART
    # ======================================

    payment_method = (
        df.groupby("Payment_Method")["Amount"]
        .sum()
    )

    plt.figure(figsize=(8, 8))

    payment_method.plot(
        kind="pie",
        autopct="%1.1f%%"
    )

    plt.ylabel("")

    plt.title("Payment Method Distribution")

    plt.tight_layout()

    plt.savefig("outputs/payment_method_pie.png")

    plt.close()

    # ======================================
    # DAILY SPENDING TREND
    # ======================================

    daily_spending = (
        df.groupby(df["Date"].dt.date)["Amount"]
        .sum()
    )

    plt.figure(figsize=(12, 6))

    daily_spending.plot(
        kind="line",
        marker="o"
    )

    plt.title("Daily Spending Trend")
    plt.xlabel("Date")
    plt.ylabel("Amount")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("outputs/daily_spending.png")

    plt.close()

    print("\n✅ All charts generated successfully!")