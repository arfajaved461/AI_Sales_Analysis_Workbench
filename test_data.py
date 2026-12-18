
import pandas as pd

# Load sales data
df = pd.read_csv("sales_data.csv")
# Display first five records
print("\nFIRST FIVE SALES RECORDS")
print(df.head())

# Total number of orders
print("\nTOTAL ORDERS:")
print(len(df))

# Total sales revenue
print("\nTOTAL SALES REVENUE:")
print(df["Sales_Amount"].sum())

# Best-selling product by revenue
print("\nPRODUCT PERFORMANCE:")
print(df.groupby("Product")["Sales_Amount"].sum().sort_values(ascending=False))

# Order status summary
print("\nORDER STATUS:")
print(df["Order_Status"].value_counts())
