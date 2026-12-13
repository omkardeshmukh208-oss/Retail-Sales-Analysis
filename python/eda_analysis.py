
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# 1. LOAD CLEANED DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset" / "cleaned_superstore.csv"
IMAGE_DIR = BASE_DIR / "images"

IMAGE_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Convert dates
df["order_date"] = pd.to_datetime(df["order_date"])
df["ship_date"] = pd.to_datetime(df["ship_date"])

sns.set_theme(style="whitegrid")

print("\n========== RETAIL SALES DATA ANALYSIS ==========")

# ==========================================
# 2. GENERAL BUSINESS KPIs
# ==========================================

total_sales = df["sales"].sum()
total_profit = df["profit"].sum()
total_orders = df["order_id"].nunique()
total_customers = df["customer_id"].nunique()
total_quantity = df["quantity"].sum()
average_order_value = total_sales / total_orders

print("\n========== KEY BUSINESS METRICS ==========")
print(f"Total Sales       : ${total_sales:,.2f}")
print(f"Total Profit      : ${total_profit:,.2f}")
print(f"Total Orders      : {total_orders:,}")
print(f"Total Customers   : {total_customers:,}")
print(f"Total Quantity    : {total_quantity:,}")
print(f"Average Order Value: ${average_order_value:,.2f}")

# ==========================================
# 3. SALES BY CATEGORY
# ==========================================

category_sales = (
    df.groupby("category")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== SALES BY CATEGORY ==========")
print(category_sales)

# ==========================================
# 4. PROFIT BY CATEGORY
# ==========================================

category_profit = (
    df.groupby("category")["profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== PROFIT BY CATEGORY ==========")
print(category_profit)

# ==========================================
# 5. SALES BY REGION
# ==========================================

region_sales = (
    df.groupby("region")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== SALES BY REGION ==========")
print(region_sales)

# ==========================================
# 6. SALES BY CUSTOMER SEGMENT
# ==========================================

segment_sales = (
    df.groupby("segment")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== SALES BY CUSTOMER SEGMENT ==========")
print(segment_sales)

# ==========================================
# 7. TOP 10 PRODUCTS BY SALES
# ==========================================

top_products = (
    df.groupby("product_name")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n========== TOP 10 PRODUCTS BY SALES ==========")
print(top_products)

# ==========================================
# 8. MONTHLY SALES TREND
# ==========================================

df["year_month"] = df["order_date"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("year_month")["sales"]
    .sum()
    .sort_index()
)

print("\n========== MONTHLY SALES TREND ==========")
print(monthly_sales)

# ==========================================
# 9. LOSS-MAKING SUB-CATEGORIES
# ==========================================

subcategory_profit = (
    df.groupby("sub_category")["profit"]
    .sum()
    .sort_values()
)

loss_making = subcategory_profit[subcategory_profit < 0]

print("\n========== LOSS-MAKING SUB-CATEGORIES ==========")
print(loss_making)

# ==========================================
# 10. CREATE VISUALIZATIONS
# ==========================================

# Chart 1: Sales by Category
plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar", title="Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(IMAGE_DIR / "sales_by_category.png")
plt.close()

# Chart 2: Profit by Category
plt.figure(figsize=(8, 5))
category_profit.plot(kind="bar", title="Total Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(IMAGE_DIR / "profit_by_category.png")
plt.close()

# Chart 3: Sales by Region
plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar", title="Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(IMAGE_DIR / "sales_by_region.png")
plt.close()

# Chart 4: Monthly Sales Trend
plt.figure(figsize=(12, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Year-Month")
plt.ylabel("Sales ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(IMAGE_DIR / "monthly_sales_trend.png")
plt.close()

# Chart 5: Top 10 Products
plt.figure(figsize=(10, 6))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales ($)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(IMAGE_DIR / "top_10_products.png")
plt.close()

print("\nAll analysis completed successfully!")
print("Charts saved in the images folder.")
