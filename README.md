# HR-Data-Collection-and-Cleaning
HR Data Analyst Internship Task 1 – HR data collection, preprocessing, data cleaning, validation, and documentation using Python, Pandas, NumPy, and Excel.


# HR Data Collection and Cleaning

**Project:** HR Data Analyst Internship – Task 1  
**Author:** Sanchita Pohkar  
**Domain:** Human Resources Analytics / Data Analytics

## Project Overview

This project demonstrates the fundamental steps involved in HR data collection, preprocessing, cleaning, and validation.

A simulated HR dataset was created containing employee information, department details, salary records, performance ratings, training hours, employment status, and joining dates.

The objective was to transform raw, inconsistent data into a structured and analysis-ready dataset.

## Objectives

- Understand HR data structures.
- Identify missing and incorrect values.
- Remove duplicate records.
- Correct data types.
- Standardize inconsistent formats.
- Validate employee records.
- Document a reproducible cleaning process.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Microsoft Excel
- CSV datasets

## Data Cleaning Process

1. Imported and inspected the raw HR dataset.
2. Identified and removed duplicate records.
3. Standardized text fields and category values.
4. Converted numeric fields into appropriate data types.
5. Corrected date formats and handled invalid dates.
6. Applied validation rules to age, salary, performance ratings, and training hours.
7. Handled missing values using median and mode imputation.
8. Validated email formatting.
9. Exported the cleaned dataset.

## Dataset Information

The project uses fictional, simulated employee records. No actual employee personal information is included.

The raw dataset contains 102 rows, including deliberately introduced duplicate records. After cleaning, 100 records remain.

## Project Files

- `HR_Raw_Dataset.csv` – Original dataset.
- `HR_Cleaned_Dataset.csv` – Cleaned dataset.
- `HR_Data_Cleaning_Workbook.xlsx` – Excel workbook containing raw data, cleaned data, cleaning log, validation, and department summary.
- `HR_Data_Cleaning.py` – Reproducible Python cleaning script.
- `HR_Data_Cleaning_Report.docx` – Project methodology and documentation.

## How to Run

Install the required libraries:

pip install pandas numpy

Place the Python script and raw CSV in the same directory, then run:

python HR_Data_Cleaning.py


The script generates the cleaned CSV dataset.

## Key Learning Outcomes

- Practical understanding of HR data preparation.
- Data quality assessment and validation.
- Handling missing and duplicate values.
- Python-based data preprocessing.
- Documentation and reproducibility.

## Disclaimer

This is an educational internship project based on simulated data. It is not actual company employee data.
