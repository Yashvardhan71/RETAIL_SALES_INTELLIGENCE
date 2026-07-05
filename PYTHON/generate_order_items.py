import random
import pandas as pd

# ----------------------------
# Reproducible Dataset
# ----------------------------

random.seed(42)

# ----------------------------
# Load Data
# ----------------------------

orders = pd.read_csv("../DATA/orders.csv")
products = pd.read_csv("../DATA/products.csv")

# ----------------------------
# Discount Probability
# ----------------------------

DISCOUNTS = [0, 5, 10, 15]
WEIGHTS = [70, 20, 8, 2]


def generate_order_items():

    rows = []

    order_item_id = 1

    for _, order in orders.iterrows():

        order_id = order["order_id"]

        # Number of products in one order
        num_products = random.choices(
            [1, 2, 3, 4, 5],
            weights=[20, 35, 25, 15, 5],
            k=1
        )[0]

        # Same product repeat nahi hoga
        selected_products = products.sample(n=num_products)

        for _, product in selected_products.iterrows():

            quantity = random.randint(1, 3)

            discount = random.choices(
                DISCOUNTS,
                weights=WEIGHTS,
                k=1
            )[0]

            rows.append({

                "order_item_id": order_item_id,

                "order_id": order_id,

                "product_id": product["product_id"],

                "quantity": quantity,

                "unit_price": product["unit_price"],

                "discount": discount

            })

            order_item_id += 1

    return pd.DataFrame(rows)


if __name__ == "__main__":

    df = generate_order_items()

    print(df.head())

    print(f"\nTotal Order Items : {len(df)}")

    df.to_csv("../DATA/order_items.csv", index=False)

    print("order_items.csv generated successfully!")