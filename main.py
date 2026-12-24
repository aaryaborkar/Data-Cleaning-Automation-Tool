import pandas as pd;
from analysis import analyze_dataset
from cleaning import clean_dataset
from validation import validate_dataset

#Load Raw Datest
file_path = "data/raw/marketing_campaign.csv"
df = pd.read_csv(file_path, sep="\t")
print("dataset loaded successfully!")

#Og shape of dataset
print("Original Dataset: ",df.shape)

#Analyze Og Dataset
print("\n================BEFORE CLEANING===============")
before_report = analyze_dataset(df)

#Clean Dtaset
print("\n================CLEANING DATA===============")
cleaned_df, cleaning_summary = clean_dataset(df)
print("Cleaning Summary: ", cleaning_summary)

# STEP 4: Validate cleaned dataset
print("\n========== AFTER CLEANING ==========")

validation_report = validate_dataset(cleaned_df)

# STEP 5: Save cleaned dataset
output_path = "data/processed/cleaned_dataset.csv"

cleaned_df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")

# STEP 6: Save cleaning summary
summary_df = pd.DataFrame(
    list(cleaning_summary.items()),
    columns=["Operation", "Result"]
)

summary_df.to_csv(
    "reports/cleaning_summary.csv",
    index=False
)

print("Cleaning report saved successfully!")

# STEP 7: Save validation report
validation_report.to_csv(
    "reports/validation_report.csv",
    index=False
)

print("Validation report saved successfully!")