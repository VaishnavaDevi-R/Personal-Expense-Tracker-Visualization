import sqlite3

DATABASE_PATH = "db/expenses.db"


def create_database():

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        Date TEXT,
        Category TEXT,
        Amount REAL,
        Payment_Method TEXT,
        Description TEXT
    )
    """)

    connection.commit()
    connection.close()


def insert_expenses(df):

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    # Clear old data
    cursor.execute("DELETE FROM expenses")

    # Insert new rows
    for _, row in df.iterrows():

        cursor.execute("""
        INSERT INTO expenses (
            Date,
            Category,
            Amount,
            Payment_Method,
            Description
        )
        VALUES (?, ?, ?, ?, ?)
        """, (
            str(row["Date"]),
            row["Category"],
            float(row["Amount"]),
            row["Payment_Method"],
            row["Description"]
        ))

    connection.commit()
    connection.close()

    print("✅ Expense data inserted into SQLite database!")