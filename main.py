
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Load raw dataset
df = pd.read_csv("raw_sales_data.csv")
original_records = len(df)
duplicates_removed = df.duplicated().sum()

# Handle missing values
for col in ["Quantity", "Price"]:
    df[col] = df[col].fillna(df[col].median())

# Remove duplicates
df = df.drop_duplicates().copy()

# Standardize text
for col in ["Customer", "Product", "Region"]:
    df[col] = df[col].astype(str).str.strip().str.title()

# Calculate sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

# Summaries
product_sales = df.groupby("Product")["Total_Sales"].sum()
region_sales = df.groupby("Region")["Total_Sales"].sum()
customer_sales = df.groupby("Customer")["Total_Sales"].sum()

# Save cleaned dataset
df.to_csv("cleaned_sales_data.csv", index=False)

# Product chart
product_sales.plot(kind="bar", title="Product-Wise Sales")
plt.ylabel("Sales (Rs.)")
plt.tight_layout()
plt.savefig("product_sales.png")
plt.close()

# Region chart
region_sales.plot(kind="pie", autopct="%1.1f%%",
                  title="Region-Wise Sales")
plt.ylabel("")
plt.tight_layout()
plt.savefig("region_sales.png")
plt.close()

# Create report
report = f"""
DATA CLEANING AND REPORTING AUTOMATION

Original Records: {original_records}
Cleaned Records: {len(df)}
Duplicates Removed: {duplicates_removed}
Missing Values After Cleaning: {df.isnull().sum().sum()}

Total Sales: Rs. {df['Total_Sales'].sum():,.2f}
Average Sales: Rs. {df['Total_Sales'].mean():,.2f}
Top Customer: {customer_sales.idxmax()}

PRODUCT-WISE SALES
{product_sales}

REGION-WISE SALES
{region_sales}

Project Completed Successfully!
"""

Path("sales_report.txt").write_text(report, encoding="utf-8")
print("Project completed successfully!")
