import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

df = pd.read_csv("customer_history.csv")

X = df.drop(columns=["customer_id", "churn"])
y = df["churn"]

groups = df["customer_id"]

splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.25,
    random_state=42
)

train_idx, test_idx = next(
    splitter.split(X, y, groups)
)

# Create training and testing datasets
X_train = X.iloc[train_idx]
X_test = X.iloc[test_idx]

y_train = y.iloc[train_idx]
y_test = y.iloc[test_idx]

train_data = X_train.copy()
train_data["churn"] = y_train

test_data = X_test.copy()
test_data["churn"] = y_test

# Save datasets
train_data.to_csv("train_data.csv", index=False)
test_data.to_csv("test_data.csv", index=False)

# Check customer leakage
train_customers = groups.iloc[train_idx]
test_customers = groups.iloc[test_idx]

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))

print("\nTraining Customers:")
print(sorted(train_customers.unique()))

print("\nTesting Customers:")
print(sorted(test_customers.unique()))

print("\nCommon Customers:")
print(set(train_customers) & set(test_customers))
