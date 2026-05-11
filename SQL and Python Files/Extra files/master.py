import pandas as pd
import os

csv_files = [
    "Customer",
    "Date",
    "Delivery",
    "Inventory",
    "Marketing",
    "Product",
    "Sales"
]

for name in csv_files:
    df = pd.read_csv(f"../data/{name}.csv")
    print(f"{name} appended with {len(df)} rows")
    print(df.isnull().sum())