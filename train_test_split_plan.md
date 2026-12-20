Train-Test Split Plan

Objective

    To divide customer history data into training and testing datasets while preventing customer leakage.

Method Used

    GroupShuffleSplit from Scikit-learn.

Configuration

- Test Size: 25%
- Random State: 42
- Group Column: customer_id

Results

Dataset| Records| Customers
Training| 120| 6
Testing| 40| 2

Customer Leakage Check

- Common customers between training and testing: 0
- Result: Passed

Conclusion

Customer-wise grouping ensures that records belonging to the same customer are not shared between training and testing datasets.
