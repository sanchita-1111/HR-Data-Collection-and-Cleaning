"""
HR Data Collection and Cleaning - reproducible workflow
Dataset: simulated HR employee records (no real personal data).
Run: pip install pandas numpy
     python HR_Data_Cleaning.py
Outputs: HR_Raw_Dataset.csv and HR_Cleaned_Dataset.csv
"""
import pandas as pd
import numpy as np

raw = pd.read_csv("HR_Raw_Dataset.csv")
print("Raw shape:", raw.shape)

# 1. Remove exact duplicate rows.
df = raw.drop_duplicates().copy()

# 2. Standardize text fields and common category variants.
text_cols = ["Employee_ID", "Employee_Name", "Department", "Job_Title",
             "Gender", "Location", "Employment_Status", "Email"]
for col in text_cols:
    df[col] = df[col].astype("string").str.strip()

df["Department"] = df["Department"].str.title()
df["Job_Title"] = df["Job_Title"].str.replace(r"\\s+", " ", regex=True).str.title()
df["Gender"] = df["Gender"].replace({"F": "Female", "M": "Male"})
df["Location"] = df["Location"].str.title()
df["Employment_Status"] = df["Employment_Status"].str.title()
df["Email"] = df["Email"].str.lower()

# 3. Convert numeric fields; malformed text becomes NaN for review.
numeric_cols = ["Age", "Salary_INR", "Performance_Rating", "Training_Hours"]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 4. Parse dates. dayfirst=True supports DD-MM-YYYY source values.
df["Date_of_Joining"] = pd.to_datetime(
    df["Date_of_Joining"], errors="coerce", dayfirst=True
)

# 5. Apply plausibility rules; out-of-range values become missing.
df.loc[~df["Age"].between(18, 65), "Age"] = np.nan
df.loc[~df["Salary_INR"].between(10000, 500000), "Salary_INR"] = np.nan
df.loc[~df["Performance_Rating"].between(1, 5), "Performance_Rating"] = np.nan
df.loc[~df["Training_Hours"].between(0, 200), "Training_Hours"] = np.nan

# 6. Impute numeric columns with median and categorical columns with mode.
for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())
for col in ["Department", "Job_Title", "Gender", "Location", "Employment_Status"]:
    mode = df[col].mode(dropna=True)
    df[col] = df[col].fillna(mode.iloc[0] if len(mode) else "Unknown")

# Use median valid joining date for missing or unparseable dates.
median_date = df["Date_of_Joining"].dropna().sort_values().iloc[
    len(df["Date_of_Joining"].dropna()) // 2
]
df["Date_of_Joining"] = df["Date_of_Joining"].fillna(median_date)
df["Date_of_Joining"] = df["Date_of_Joining"].dt.strftime("%Y-%m-%d")

# 7. Validate email syntax without deleting employee records.
email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}$"
df["Email_Validation"] = np.where(
    df["Email"].str.match(email_pattern, na=False), "Valid", "Review"
)

# 8. Export the analysis-ready dataset.
df["Age"] = df["Age"].round().astype(int)
df["Salary_INR"] = df["Salary_INR"].round().astype(int)
df["Performance_Rating"] = df["Performance_Rating"].round(1)
df["Training_Hours"] = df["Training_Hours"].round(1)
df.to_csv("HR_Cleaned_Dataset.csv", index=False)

# 9. Basic validation checks.
assert not df.duplicated().any()
assert df["Age"].between(18, 65).all()
assert df["Performance_Rating"].between(1, 5).all()
print("Cleaned shape:", df.shape)
print("Missing cells:", int(df.isna().sum().sum()))
print(df.groupby("Department")["Employee_ID"].count())
