import sys
import pandas as pd


def audit_csv(file_path):
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"ERROR: Could not read the CSV file: {e}")
        return

    print("CSV Grade Audit Report")
    print("=" * 50)
    print(f"File: {file_path}")
    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")

    print("\nColumn Names:")
    for col in df.columns:
        print(f"- {col}")

    print("\nMissing Values by Column:")
    print(df.isnull().sum())

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        print("\nWARNING: No numeric grade columns found.")
    else:
        print("\nSummary Statistics:")
        print(numeric_df.describe().round(2))

        print("\nInvalid Score Check:")
        invalid_found = False

        for col in numeric_df.columns:
            invalid_rows = df[(df[col] < 0) | (df[col] > 100)]
            if not invalid_rows.empty:
                invalid_found = True
                print(f"- {col}: {len(invalid_rows)} invalid score(s) outside 0-100")

        if not invalid_found:
            print("No invalid scores found.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python audit.py <csv_file_path>")
    else:
        audit_csv(sys.argv[1])