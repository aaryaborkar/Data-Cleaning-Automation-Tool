import pandas as pd;
import numpy as np;

def clean_dataset(df):
    df = df.copy();  # Work on a copy; preserve original data
    summary = {}

    # 1. Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ","_")
    )

    # 2. Remove extra spaces from text columns
    text_columns = df.select_dtypes(include=["object","string"]).columns
    for col in text_columns:
        df[col] = df[col].str.strip()


    # 3. Remove exact duplicate rows
    before = len(df)
    df = df.drop_duplicates()
    summary["duplicates_removed"] = before-len(df)

    # 4. Convert numerical columns safely
    numeric_columns = [
        "year_birth",
        "income",
        "kidhome",
        "teenhome",
        "recency",
        "mntwines",
        "mntfruits",
        "mntmeatproducts",
        "mntfishproducts",
        "mntsweetproducts",
        "mntgoldprods"
    ]

    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce"
            )

    # 5. Handle missing Income using median
    if "income" in df.columns:
        median_income = df["income"].median()
        df["income"] = df["income"].fillna(median_income)

        summary["income_median_used"] = median_income

    # 6. Convert enrollment date
    if "dt_customer" in df.columns:
        df["dt_customer"]  = pd.to_datetime(df["dt_customer"], format="%d-%m-%Y", errors="coerce")

    # 7. Flag suspicious birth years
    if "year_birth" in df.columns:
        df["invalid_birth_year"] = (
            (df["year_birth"]<1900) | (df["year_birth"]>2026)
        )

    summary["invalid_birth_year"] = int(df["invalid_birth_year"].sum())

    return df, summary


    