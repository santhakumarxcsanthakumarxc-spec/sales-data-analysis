"""
Sales Data Analysis Project
Run: python sales_analysis.py
Install: pip install pandas matplotlib
"""
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv("sales_data_raw.csv")

# 2. Inspect the data
print("First five rows:")
print(df.head())
print("\nDataset information:")
print(df.info())
print("\nMissing values:")
print(df.isnull().sum())

# 3. Clean the data
df = df.drop_duplicates()
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
df["City"] = df["City"].fillna("Unknown")
df["Customer_ID"] = df["Customer_ID"].fillna("Unknown")
df = df.dropna(subset=["Order_Date", "Sales", "Profit"])
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

# 4. Calculate key business metrics
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order_ID"].nunique()
total_customers = df["Customer_ID"].nunique()
average_order_value = total_sales / total_orders if total_orders else 0

print("\nKEY PERFORMANCE INDICATORS")
print(f"Total Sales: ₹{total_sales:,.2f}")
print(f"Total Profit: ₹{total_profit:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Unique Customers: {total_customers:,}")
print(f"Average Order Value: ₹{average_order_value:,.2f}")

# 5. Category and regional analysis
print("\nSales by Category:")
print(df.groupby("Category")["Sales"].sum().sort_values(ascending=False))

print("\nSales by Region:")
print(df.groupby("Region")["Sales"].sum().sort_values(ascending=False))

print("\nTop 10 Products by Sales:")
print(df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(10))

# 6. Monthly sales trend
monthly_sales = df.groupby("Month", as_index=False)["Sales"].sum()
monthly_sales = monthly_sales.sort_values("Month")
plt.figure(figsize=(11, 5))
plt.plot(monthly_sales["Month"], monthly_sales["Sales"], marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales (₹)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_sales_trend.png", dpi=150)
plt.show()

# 7. Export cleaned data
df.to_csv("sales_data_cleaned.csv", index=False)
print("\nCleaned dataset saved as sales_data_cleaned.csv")
