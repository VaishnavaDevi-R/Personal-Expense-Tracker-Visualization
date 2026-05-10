import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ======================================
# PAGE CONFIG
# ======================================

st.set_page_config(
    page_title="Personal Expense Tracker Dashboard",
    layout="wide"
)

# ======================================
# TITLE
# ======================================

st.title("💸 Personal Expense Tracker Dashboard")

# ======================================
# LOAD DATA
# ======================================

df = pd.read_csv("data/expenses.csv")

df["Date"] = pd.to_datetime(df["Date"])

# ======================================
# SIDEBAR FILTER
# ======================================

st.sidebar.header("Filter Expenses")

selected_category = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

filtered_df = df[
    df["Category"].isin(selected_category)
]

# ======================================
# KPI SECTION
# ======================================

total_spending = filtered_df["Amount"].sum()

average_spending = round(
    filtered_df["Amount"].mean(),
    2
)

highest_expense = filtered_df["Amount"].max()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Spending",
    f"₹{total_spending}"
)

col2.metric(
    "Average Expense",
    f"₹{average_spending}"
)

col3.metric(
    "Highest Expense",
    f"₹{highest_expense}"
)

# ======================================
# CATEGORY-WISE BAR CHART
# ======================================

st.subheader("📊 Category-wise Spending")

category_spending = (
    filtered_df.groupby("Category")["Amount"]
    .sum()
)

st.bar_chart(category_spending)

# ======================================
# MONTHLY TREND
# ======================================

st.subheader("📈 Monthly Spending Trend")

monthly_spending = (
    filtered_df.groupby(
        filtered_df["Date"].dt.strftime("%B")
    )["Amount"]
    .sum()
)

st.line_chart(monthly_spending)

# ======================================
# PAYMENT METHOD PIE CHART
# ======================================

st.subheader("💳 Payment Method Distribution")

payment_method = (
    filtered_df.groupby("Payment_Method")["Amount"]
    .sum()
)

fig, ax = plt.subplots()

ax.pie(
    payment_method,
    labels=payment_method.index,
    autopct="%1.1f%%"
)

st.pyplot(fig)

# ======================================
# DATASET PREVIEW
# ======================================

st.subheader("📁 Expense Dataset Preview")

st.dataframe(filtered_df)

# ======================================
# DOWNLOAD BUTTON
# ======================================

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Filtered Data",
    data=csv,
    file_name="filtered_expenses.csv",
    mime="text/csv"
)