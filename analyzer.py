import pandas as pd

# 1. Load the CSV dataset
df = pd.read_csv("sales_data.csv")

# 2. Create a new column for Total Revenue per order
df["Total_Revenue"] = df["Quantity"] * df["Price"]

print("=== SALES DATA SUMMARY ===\n")

# 3. Calculate overall business metrics
total_sales = df["Total_Revenue"].sum()
total_orders = len(df)
print(f"Total Orders Processed: {total_orders}")
print(f"Total Revenue Generated: ₹{total_sales:,}\n")

# 4. Group revenue by City (highest to lowest)
city_sales = df.groupby("City")["Total_Revenue"].sum().sort_values(ascending=False)
print("--- Revenue by City ---")
for city, revenue in city_sales.items():
    print(f"{city}: ₹{revenue:,}")

# 5. Find the top-selling product by quantity
top_product = df.groupby("Product")["Quantity"].sum().idxmax()
top_qty = df.groupby("Product")["Quantity"].sum().max()
print(f"\nTop Selling Product: {top_product} ({top_qty} units sold)")

# 6. Export the cleaned report to a new CSV file
df.to_csv("cleaned_sales_report.csv", index=False)
print("\nSaved detailed report to 'cleaned_sales_report.csv'!")
