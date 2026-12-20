Customer Churn Prediction – Customer History Preparation

Project Overview

This project focuses on preparing customer history data for a Customer Churn Prediction project using Python.

Objective

To clean, standardize, encode, validate, and split customer data for further machine learning analysis.

Tools Used

- Python
- Pandas
- Scikit-learn
- Google Colab
- GitHub

Dataset Overview

- Total Records: 160
- Total Customers: 8
- Total Features: 6

Data Preparation Steps

1. Loaded and inspected the dataset.
2. Checked missing values and duplicate records.
3. Standardized contract categories.
4. Encoded contract values:
   - Monthly: 0
   - Quarterly: 1
   - Annual: 2
5. Split the dataset using GroupShuffleSplit to prevent customer leakage.
6. Validated training and testing datasets.

Train-Test Split

- Training Records: 120
- Testing Records: 40
- Training Customers: 6
- Testing Customers: 2
- Common Customers: 0

Validation Results

- Missing Values: 0
- Duplicate Rows: 0
- Both datasets contain churn classes 0 and 1.

Output Files

- customer_history.csv
- validation_report.csv
- assumptions_and_decisions.txt
- train_data.csv
- test_data.csv
- project_summary.txt

Conclusion

Customer history data was successfully cleaned, encoded, validated, and divided into training and testing datasets using customer-wise grouping.
