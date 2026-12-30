import pandas as pd

# Read the two files
raw = pd.read_csv("orders_raw.csv")
stores = pd.read_csv("dark_stores.csv")

# 1. Remove exact duplicate rows
no_dups = raw.drop_duplicates()

# 2. Remove test records
no_tests = no_dups[no_dups["customer_id"] != "test_01"]

# 3. Replace the messy city names with the correct city and add the cluster
clean = no_tests.drop(columns="city").merge(stores, on="store_id", how="left")

# 4. Save the clean file
clean.to_csv("orders_clean.csv", index=False)

# Reconciliation table
table = pd.DataFrame({
    "step": ["raw rows", "duplicates removed", "test records removed",
             "clean rows", "cancelled", "delivered"],
    "rows": [len(raw), len(raw) - len(no_dups), len(no_dups) - len(no_tests),
             len(clean), (clean["status"] == "cancelled").sum(),
             (clean["status"] == "delivered").sum()],
})
print(table.to_string(index=False))
