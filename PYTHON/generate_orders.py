import random
from datetime import datetime, timedelta

import pandas as pd

# ----------------------------
# Reproducible Dataset
# ----------------------------

random.seed(42)

# ----------------------------
# Load Master Data
# ----------------------------

customers = pd.read_csv("../DATA/customers.csv")
employees = pd.read_csv("../DATA/employees.csv")

# ----------------------------
# Date Generator
# ----------------------------

start_date = datetime(2023, 1, 1)
end_date = datetime(2025, 12, 31)


def random_date():

    while True:

        days = random.randint(0, (end_date - start_date).days)

        date = start_date + timedelta(days=days)

        weight = 1

        # Weekend Boost
        if date.weekday() >= 5:
            weight += 1

        # Festival Season Boost
        if date.month in [10, 11, 12]:
            weight += 2

        if random.randint(1, 3) <= weight:
            return date.date()


# ----------------------------
# Generate Orders
# ----------------------------

def generate_orders():

    rows = []

    order_id = 1

    for customer_id in customers["customer_id"]:

        # Customer Segmentation
        r = random.random()

        if r < 0.60:
            num_orders = random.randint(3, 5)

        elif r < 0.90:
            num_orders = random.randint(6, 10)

        else:
            num_orders = random.randint(11, 20)

        # Generate Orders
        for _ in range(num_orders):

            store_id = random.randint(1, 20)

            # Employees of selected store
            eligible = employees[
                employees["store_id"] == store_id
            ]

            employee_id = random.choice(
                eligible["employee_id"].tolist()
            )

            rows.append({

                "order_id": order_id,

                "customer_id": customer_id,

                "store_id": store_id,

                "employee_id": employee_id,

                "order_date": random_date(),

                "total_amount": 0

            })

            order_id += 1

    return pd.DataFrame(rows)


# ----------------------------
# Main
# ----------------------------

if __name__ == "__main__":

    df = generate_orders()

    print(df.head())

    print(f"\nTotal Orders : {len(df)}")

    df.to_csv("../DATA/orders.csv", index=False)

    print("orders.csv generated successfully!")