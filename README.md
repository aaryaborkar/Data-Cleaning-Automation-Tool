# Data Cleaning Automation Tool

A Python-based data cleaning and preprocessing project that automates data quality checks, handles missing values, removes duplicate records, validates data, and generates clean datasets and reports.

## Project Overview

This project uses the **Customer Personality Analysis** dataset to demonstrate an automated data cleaning workflow.

Python, Pandas, and NumPy are used for data analysis, cleaning, and validation. Tableau is used to create interactive visualizations and a data quality dashboard.

## Tech Stack

- Python
- Pandas
- NumPy
- Tableau
- Git and GitHub

## Project Workflow

1. Load the raw customer dataset.
2. Analyze dataset structure and data quality.
3. Standardize column names.
4. Handle missing values using median imputation.
5. Remove duplicate records.
6. Validate data types and suspicious values.
7. Export the cleaned dataset and quality reports.
8. Visualize customer insights and cleaning results using Tableau.

## Project Structure

```text
Data-Cleaning-Automation-Tool/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── reports/
├── logs/
├── analysis.py
├── cleaning.py
├── validation.py
├── main.py
├── requirements.txt
└── README.md
```

## Key Features

- Automated dataset analysis
- Missing value detection and handling
- Duplicate record removal
- Column name standardization
- Data type conversion
- Data validation
- Automated CSV report generation
- Tableau data quality dashboard

## Dashboard

The Tableau dashboard presents:
- Total customer records
- Average customer income
- Customer spending by product category
- Customer education distribution
- Customer income distribution
- Data quality metrics
- Cleaning operations summary

## How to Run

Clone the repository:

```bash
git clone https://github.com/aaryaborkar/Data-Cleaning-Automation-Tool.git
```

Navigate to the project folder:

```bash
cd Data-Cleaning-Automation-Tool
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Place the dataset in `data/raw/` and run:

```bash
python main.py
```

## Dataset

Customer Personality Analysis dataset from Kaggle:

https://www.kaggle.com/datasets/imakash3011/customer-personality-analysis

## Project Outcome

The project demonstrates how Python can automate data preprocessing and quality validation, while Tableau helps communicate the results through visual analytics.

## Dashboard Preview

![Customer Personality Analysis Dashboard](images/customer_dashboard.png)