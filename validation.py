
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

    # 6. Check whether income has missing values
    if "income" in df.columns:
        missing_income = int(df["income"].isnull().sum())
    else:
        missing_income = None

    # 7. Create validation report
    report = pd.DataFrame([
        {
            "Check": "Total Records",
            "Result": total_rows,
            "Status": "PASS" if total_rows > 0 else "FAIL"
        },
        {
            "Check": "Total Columns",
            "Result": total_columns,
            "Status": "PASS" if total_columns > 0 else "FAIL"
        },
        {
            "Check": "Total Missing Values",
            "Result": missing_values,
            "Status": "PASS" if missing_values == 0 else "CHECK"
        },
        {
            "Check": "Duplicate Records",
            "Result": duplicate_rows,
            "Status": "PASS" if duplicate_rows == 0 else "CHECK"
        },
        {
            "Check": "Invalid Birth Years",
            "Result": invalid_birth_years,
            "Status": "PASS" if invalid_birth_years == 0 else "CHECK"
        },
        {
            "Check": "Missing Income Values",
            "Result": missing_income,
            "Status": (
                "PASS" if missing_income == 0
                else "CHECK" if missing_income is not None
                else "NOT APPLICABLE"
            )
        }
    ])

    # 8. Display validation report
    print("\nValidation Report:")
    print(report.to_string(index=False))

    # 9. Overall validation summary
    failed_checks = report[
        report["Status"].isin(["FAIL", "CHECK"])
    ]

    if failed_checks.empty:
        print("\nOverall Status: ALL CHECKS PASSED")
    else:
        print("\nOverall Status: SOME CHECKS NEED ATTENTION")

    print("\nValidation completed!")

    # 10. Return report to main.py
    return report

