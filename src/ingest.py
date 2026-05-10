import pandas as pd


def load_expense_data(file_path):

    # Read CSV file
    df = pd.read_csv(file_path)

    # Convert date column
    df["Date"] = pd.to_datetime(df["Date"])

    # Remove duplicate values
    df.drop_duplicates(inplace=True)

    # Remove missing values
    df.dropna(inplace=True)

    # Convert Amount column
    df["Amount"] = pd.to_numeric(df["Amount"])

    return df