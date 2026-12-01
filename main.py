
# DATA CLEANING & REPORTING AUTOMATION
# Python Internship Project

import pandas as pd
import matplotlib.pyplot as plt

# STEP 1: CREATE DATASET

data = {
    "Customer": ["Ravi", "Sita", "Arun", "Ravi", "Priya",
                 "Kiran", "Sita", "Manoj", "Priya", "Arun"],
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile",
                "Tablet", "Mobile", "Laptop", "Mobile", "Tablet"],
    "Quantity": [2, 1, None, 2, 3, 1, 1, None, 3, 2],
    "Price": [50000, 15000, 20000, 50000, None,
              20000, 15000, 50000, 15000, 20000],
    "Region": ["South", "North", "East", "South", "West",
               "North", "North", "East", "West", "East"]
}

df = pd.DataFrame(data)

print("\nORIGINAL DATASET")
print(df)

# STEP 2: CHECK MISSING VALUES

print("\nMISSING VALUES BEFORE CLEANING")
print(df.isnull().sum())

# STEP 3: HANDLE MISSING VALUES

df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
df["Price"] = df["Price"].fillna(df["Price"].median())

# STEP 4: REMOVE DUPLICATES

df = df.drop_duplicates()

# STANDARDIZE DATA

for column in ["Customer", "Product", "Region"]:
    df[column] = df[column].str.strip().str.title()

print("\nCLEANED DATASET")
print(df)

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS:", df.duplicated().sum())

# STEP 5: CALCULATE SALES

df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\nAUTOMATED SALES REPORT")
print("Total Records:", len(df))
print("Total Sales:", df["Total_Sales"].sum())
print("Average Sales:", round(df["Total_Sales"].mean(), 2))

# PRODUCT-WISE SALES

product_sales = df.groupby("Product")["Total_Sales"].sum()

print("\nPRODUCT-WISE SALES")
print(product_sales)

# REGION-WISE SALES

region_sales = df.groupby("Region")["Total_Sales"].sum()

print("\nREGION-WISE SALES")
print(region_sales)

# TOP CUSTOMER

customer_sales = df.groupby("Customer")["Total_Sales"].sum()

print("\nTOP CUSTOMER:", customer_sales.idxmax())

# STEP 6: PRODUCT-WISE CHART

plt.figure(figsize=(8, 5))
product_sales.plot(kind="bar")
plt.title("Product-Wise Sales Analysis")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("product_sales.png")
plt.show()

# STEP 7: REGION-WISE CHART

plt.figure(figsize=(7, 5))
region_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Region-Wise Sales Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("region_sales.png")
plt.show()

# STEP 8: EXPORT DATASET AND REPORT

df.to_csv("cleaned_sales_data.csv", index=False)

report = f"""
DATA CLEANING AND REPORTING AUTOMATION
======================================

Total Records: {len(df)}
Total Sales: {df['Total_Sales'].sum()}
Average Sales: {df['Total_Sales'].mean():.2f}
Missing Values: {df.isnull().sum().sum()}
Duplicate Records: {df.duplicated().sum()}

PRODUCT-WISE SALES:
{product_sales}

REGION-WISE SALES:
{region_sales}

TOP CUSTOMER: {customer_sales.idxmax()}

PROJECT COMPLETED SUCCESSFULLY!
"""

with open("sales_report.txt", "w") as file:
    file.write(report)

print("\nPROJECT COMPLETED SUCCESSFULLY!")
print("Cleaned CSV, charts and report generated.")
