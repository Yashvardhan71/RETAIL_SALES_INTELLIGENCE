import pandas as pd

# ----------------------------
# Load Data
# ----------------------------

orders = pd.read_csv("../DATA/orders.csv")
order_items = pd.read_csv("../DATA/order_items.csv")
payments = pd.read_csv("../DATA/payments.csv")

# ----------------------------
# Calculate Line Total
# ----------------------------

order_items["line_total"] = (
    order_items["unit_price"]
    * order_items["quantity"]
    * (1 - order_items["discount"] / 100)
)

# ----------------------------
# Calculate Order Total
# ----------------------------

order_totals = (
    order_items
    .groupby("order_id")["line_total"]
    .sum()
    .round(2)
    .reset_index()
)

order_totals.rename(
    columns={"line_total": "total_amount"},
    inplace=True
)

# ----------------------------
# Update Orders
# ----------------------------

orders = orders.drop(columns=["total_amount"])

orders = orders.merge(
    order_totals,
    on="order_id",
    how="left"
)

orders["total_amount"] = orders["total_amount"].fillna(0)

# ----------------------------
# Failed Payments = 0 Revenue
# ----------------------------

failed_orders = payments.loc[
    payments["payment_status"] == "Failed",
    "order_id"
]

orders.loc[
    orders["order_id"].isin(failed_orders),
    "total_amount"
] = 0

# ----------------------------
# Save
# ----------------------------

orders.to_csv("../DATA/orders.csv", index=False)

print(orders.head())

print("\nOrders updated successfully!")