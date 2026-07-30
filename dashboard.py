import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df = pd.read_csv("data/train.csv")
df = df.dropna(subset=["Postal Code"])
fig, ax = plt.subplots(2, 2, figsize=(16, 10))

fig.suptitle(
    "Superstore Sales Dashboard",
    fontsize=20,
    fontweight="bold",
    color="green",

)
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month_name()

city_sales = df.groupby("City")["Sales"].sum().sort_values(ascending=False)

category_sales = df.groupby("Category")["Sales"].sum()

month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

month_sales = (
    df.groupby("Month")["Sales"]
      .sum()
      .reindex(month_order)
)

ship_mode = df["Ship Mode"].value_counts()
## TOTAL SALES
total_sales=df['Sales'].sum()
fig.text(
    0.05,
    0.85,
    f"💰 Total Sales\n₹{total_sales:,.0f}",
    fontsize=14,
    fontweight="bold",
    bbox=dict(
        facecolor="lightgreen",
        edgecolor="black",
        boxstyle="round,pad=0.5"
    )
)
## TOTAL ORDERS
total_orders=df['Order ID'].nunique()
fig.text(
    0.35,
    0.85,
    f"🛒 Total Orders\n{total_orders}",
    fontsize=14,
    fontweight="bold",
    bbox=dict(
        facecolor="lightblue",
        edgecolor="black",
        boxstyle="round,pad=0.5"
    )
)

## TOTAL CUSTOMERS
total_customers=df["Customer ID"].nunique()
fig.text(
    0.85,
    0.85,
    f"👥 Customers\n{total_customers}",
    fontsize=14,
    fontweight="bold",
    bbox=dict(
        facecolor="lightpink",
        edgecolor="black",
        boxstyle="round,pad=0.5"
    )
)

## top 10 cities with high sales
city_sales.head(10).plot(
    kind="bar",
    ax=ax[0, 0],
    color="steelblue"
)

ax[0,0].set_title("Top 10 Cities")
ax[0,0].set_xlabel("City")
ax[0,0].set_ylabel("Sales")
ax[0,0].tick_params(axis="x", rotation=45)

category_sales.plot(
    kind="bar",
    ax=ax[0,1],
    color="green"
)

ax[0,1].set_title("Sales by Category")
ax[0,1].set_xlabel("Category")
ax[0,1].set_ylabel("Sales")

month_sales.plot(
    kind="line",
    marker="o",
    ax=ax[1,0],
    color="red"
)

ax[1,0].set_title("Monthly Sales")
ax[1,0].set_xlabel("Month")
ax[1,0].set_ylabel("Sales")

ship_mode.plot(
    kind="bar",
    ax=ax[1,1],
    color="purple"
)

ax[1,1].set_title("Orders by Ship Mode")
ax[1,1].set_xlabel("Ship Mode")
ax[1,1].set_ylabel("Orders")

fig.set_facecolor("white")
plt.tight_layout()
plt.subplots_adjust(top=0.82)
# plt.savefig(
#     "output/dashboard.png",
#     dpi=300,
#     bbox_inches="tight"
# )
plt.show()