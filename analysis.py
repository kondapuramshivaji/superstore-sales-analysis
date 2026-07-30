import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================
# Load Dataset
# ==========================
df = pd.read_csv("data/train.csv")

# ==========================
# Data Cleaning
# ==========================
df = df.dropna(subset=["Postal Code"])

# ==========================
# Feature Engineering
# ==========================
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month_name()
df["Day"] = df["Order Date"].dt.day
df["Day Name"] = df["Order Date"].dt.day_name()
df["Quarter"] = df["Order Date"].dt.quarter

df["Weekend"] = np.where(
    df["Day Name"].isin(["Saturday", "Sunday"]),
    "Yes",
    "No"
)

df["High_Sales"] = np.where(
    df["Sales"] >= 500,
    "High",
    "Low"
)

# ==========================
# Exploratory Data Analysis
# ==========================

# Top 10 Cities by Sales
city_sales = df.groupby("City")["Sales"].sum().sort_values(ascending=False)

city_sales.head(10).plot(
    kind="bar",
    figsize=(10, 5),
    color="steelblue"
)

plt.title("Top 10 Cities by Sales")
plt.xlabel("City")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.show()


# Sales by Category
category_sales = df.groupby("Category")["Sales"].sum()

category_sales.plot(
    kind="bar",
    figsize=(10, 6),
    color="steelblue"
)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.show()


# Sales by Sub-Category
sub_sales = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False)

sub_sales.plot(
    kind="bar",
    figsize=(12, 6),
    color="steelblue"
)

plt.title("Sales by Sub-Category")
plt.xlabel("Sub-Category")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.show()


# Region Sales
region_sales = df.groupby("Region")["Sales"].sum()

region_sales.plot(
    kind="bar",
    figsize=(8, 5),
    color="steelblue"
)

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.show()


# Customer Segment
segment_sales = df.groupby("Segment")["Sales"].sum()

segment_sales.plot(
    kind="bar",
    figsize=(8, 5),
    color="steelblue"
)

plt.title("Sales by Customer Segment")
plt.xlabel("Segment")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.show()


# Sales by Year
year_sales = df.groupby("Year")["Sales"].sum()

year_sales.plot(
    kind="bar",
    figsize=(8, 5),
    color="steelblue"
)

plt.title("Sales by Year")
plt.xlabel("Year")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.show()


# Sales by Month
month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

month_sales = (
    df.groupby("Month")["Sales"]
      .sum()
      .reindex(month_order)
)

month_sales.plot(
    kind="bar",
    figsize=(10, 5),
    color="steelblue"
)

plt.title("Sales by Month")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.show()


# Top 10 Customers
customer_sales = (
    df.groupby("Customer Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
)

customer_sales.head(10).plot(
    kind="barh",
    figsize=(10, 6),
    color="steelblue"
)

plt.title("Top 10 Customers by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Customer Name")
plt.grid(True)
plt.tight_layout()
plt.show()


# Top 10 Products
product_sales = (
    df.groupby("Product Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
)

product_sales.head(10).plot(
    kind="barh",
    figsize=(10, 6),
    color="steelblue"
)

plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product Name")
plt.grid(True)
plt.tight_layout()
plt.show()


# Ship Mode Analysis
ship_mode = df["Ship Mode"].value_counts()

ship_mode.plot(
    kind="bar",
    figsize=(8, 5),
    color="steelblue"
)

plt.title("Orders by Ship Mode")
plt.xlabel("Ship Mode")
plt.ylabel("Number of Orders")
plt.grid(True)
plt.tight_layout()
plt.show()