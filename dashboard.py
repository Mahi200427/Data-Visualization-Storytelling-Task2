import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Sample - Superstore.csv", encoding='latin1')

# Convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# ------------------------------
# KPI Calculations
# ------------------------------
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order ID'].nunique()
avg_order_value = total_sales / total_orders

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Average Order Value:", round(avg_order_value, 2))

sns.set_style("whitegrid")

# ------------------------------
# 1. Sales by Category
# ------------------------------
plt.figure(figsize=(8,5))
sales_category = df.groupby('Category')['Sales'].sum().sort_values()
sales_category.plot(kind='bar')
plt.title("Sales by Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.show()

# ------------------------------
# 2. Profit by Category
# ------------------------------
plt.figure(figsize=(8,5))
profit_category = df.groupby('Category')['Profit'].sum().sort_values()
profit_category.plot(kind='bar')
plt.title("Profit by Category")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("profit_by_category.png")
plt.show()

# ------------------------------
# 3. Monthly Sales Trend
# ------------------------------
df['Month-Year'] = df['Order Date'].dt.to_period('M')
monthly_sales = df.groupby('Month-Year')['Sales'].sum()

plt.figure(figsize=(12,5))
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.ylabel("Sales")
plt.xlabel("Month")
plt.tight_layout()
plt.savefig("monthly_sales_trend.png")
plt.show()

# ------------------------------
# 4. Sales by Region
# ------------------------------
plt.figure(figsize=(8,5))
region_sales = df.groupby('Region')['Sales'].sum()
region_sales.plot(kind='bar')
plt.title("Sales by Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_by_region.png")
plt.show()

# ------------------------------
# 5. Top 10 Products
# ------------------------------
top_products = df.groupby('Product Name')['Sales'].sum().nlargest(10)

plt.figure(figsize=(10,6))
top_products.sort_values().plot(kind='barh')
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.tight_layout()
plt.savefig("top_10_products.png")
plt.show()

print("\nDashboard charts saved successfully!")