import pandas as pd

train_data = pd.read_csv("train_data.csv")
test_data = pd.read_csv("test_data.csv")

print("TRAIN DATA VALIDATION")

print("\nMissing Values:")
print(train_data.isnull().sum())

print("\nDuplicate Rows:")
print(train_data.duplicated().sum())

print("\nChurn Distribution:")
print(train_data["churn"].value_counts())

print("\nTEST DATA VALIDATION")

print("\nMissing Values:")
print(test_data.isnull().sum())

print("\nDuplicate Rows:")
print(test_data.duplicated().sum())

print("\nChurn Distribution:")
print(test_data["churn"].value_counts())

print("\nTRAIN SHAPE:", train_data.shape)
print("TEST SHAPE:", test_data.shape)

print("\nValidation Completed!")
