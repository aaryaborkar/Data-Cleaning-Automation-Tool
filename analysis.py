import pandas as pd;
import numpy as np;

def analyze_dataset(df):
    print("\n===========DATASET OVERVIEW============")
    print("Rows: ", df.shape[0])
    print("Columns: ", df.shape[1])

    print("\n===========COLUMN INFORMATION============")
    df.info()

    print("\n===========MISSING VALUES============")
    print(df.isnull().sum())

    print("\n===========DUPLICATE VALUES============")
    print("Duplicate rows:",df.duplicated().sum())

    print("\n===========UNIQUE VALUES============")
    print(df.nunique())

    print("\n===========STATISTICAL SUMMARY============")
    print(df.describe(include = "all"))

    print("\n===========MISSING PERCENTAGE============")
    missing_percentage = (
        df.isnull().sum()/len(df)
    )*100

    print(missing_percentage.round(2))

    return{
        "rows":df.shape[0],
        "columns":df.shape[1],
        "missing ":df.isnull().sum(),
        "duplicates":df.nunique()
    }

