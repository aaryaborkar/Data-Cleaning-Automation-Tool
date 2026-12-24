
import pandas as pd


def validate_dataset(df):

    print("\n========== DATA VALIDATION ==========")

    # 1. Total records
    total_rows = len(df)

    # 2. Total columns
    total_columns = len(df.columns)

    # 3. Total missing values
    missing_values = int(df.isnull().sum().sum())

    # 4. Duplicate records
    duplicate_rows = int(df.duplicated().sum())

    # 5. Invalid birth years
    if "invalid_birth_year" in df.columns:
        invalid_birth_years = int(
            df["invalid_birth_year"].sum()
        )
    else:
        invalid_birth_years = 0

    # Create validation report
    report = pd.DataFrame([
        {
            "Check": "Total Records",
            "Result": total_rows
        },
        {
            "Check": "Total Columns",
            "Result": total_columns
        },
        {
            "Check": "Total Missing Values",
            "Result": missing_values
        },
        {
            "Check": "Duplicate Records",
            "Result": duplicate_rows
        },
        {
            "Check": "Invalid Birth Years",
            "Result": invalid_birth_years
        }
    ])

    print(report)

    print("\nValidation completed!")

    return report
