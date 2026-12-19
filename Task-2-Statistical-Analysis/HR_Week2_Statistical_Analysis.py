"""
Week 2: HR Statistical Analysis and Trend Identification
Input: HR_Cleaned_Dataset.csv (from Week 1)
Install: pip install pandas numpy scipy matplotlib openpyxl
Run: python HR_Week2_Statistical_Analysis.py
Keep this script in the same folder as HR_Cleaned_Dataset.csv.
"""
from pathlib import Path
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
df = pd.read_csv(BASE_DIR / "HR_Cleaned_Dataset.csv")
df["Department"] = df["Department"].replace({"Hr": "HR", "It": "IT"})
numeric = ["Age", "Salary_INR", "Performance_Rating", "Training_Hours"]

# Descriptive statistics: central tendency and variability.
print("Descriptive statistics:")
print(df[numeric].describe().T)
print("\\nMedians:\\n", df[numeric].median())
print("\\nModes:\\n", df[numeric].mode().iloc[0])

# Department-level summaries.
print("\\nDepartment summary:")
print(df.groupby("Department").agg(
    Employee_Count=("Employee_ID", "count"),
    Average_Salary=("Salary_INR", "mean"),
    Average_Performance=("Performance_Rating", "mean"),
    Average_Training_Hours=("Training_Hours", "mean")
).round(2))

# Correlation tests. Spearman is useful for ordinal performance ratings.
for x in ["Training_Hours", "Salary_INR", "Age"]:
    pearson = stats.pearsonr(df[x], df["Performance_Rating"])
    spearman = stats.spearmanr(df[x], df["Performance_Rating"])
    print(f"\\n{x} vs performance")
    print("Pearson:", pearson)
    print("Spearman:", spearman)

# Hypothesis test 1: mean salary differences across departments.
salary_groups = [g["Salary_INR"].values for _, g in df.groupby("Department")]
print("\\nSalary ANOVA:", stats.f_oneway(*salary_groups))

# Hypothesis test 2: performance-rating distributions by department.
rating_groups = [g["Performance_Rating"].values for _, g in df.groupby("Department")]
print("Performance Kruskal-Wallis:", stats.kruskal(*rating_groups))

# Visualizations saved beside this script.
plt.hist(df["Salary_INR"], bins=10, edgecolor="black")
plt.title("Employee Salary Distribution")
plt.xlabel("Salary (INR)")
plt.ylabel("Employee Count")
plt.tight_layout()
plt.savefig(BASE_DIR / "salary_distribution.png")
plt.close()

plt.scatter(df["Training_Hours"], df["Performance_Rating"])
plt.title("Training Hours vs Performance Rating")
plt.xlabel("Training Hours")
plt.ylabel("Performance Rating")
plt.tight_layout()
plt.savefig(BASE_DIR / "training_vs_performance.png")
plt.close()
