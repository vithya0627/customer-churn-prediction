import pandas as pd
df = pd.read_csv("practice-data.csv")

print("Dataset Shape:", df.shape)
print("\nFirst 5 Records:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())

df["contract"] = (
    df["contract"]
    .astype(str)
    .str.strip()
    .str.lower()
)

contract_mapping = {
    "monthly": 0,
    "quarterly": 1,
    "annual": 2
}

df["contract"] = df["contract"].map(contract_mapping)
print("\nEncoded Contract Values:")
print(df["contract"].value_counts())

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

df.to_csv("customer_history.csv", index=False)

print("\nCustomer history preparation completed!")
