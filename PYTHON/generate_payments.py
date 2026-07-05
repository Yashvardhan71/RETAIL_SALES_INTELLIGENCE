import random
import pandas as pd

random.seed(42)

orders = pd.read_csv("../DATA/orders.csv")

PAYMENT_METHODS = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Cash",
    "Net Banking"
]

PAYMENT_WEIGHTS = [45, 20, 15, 15, 5]


def generate_payments():

    rows = []

    payment_id = 1

    for _, order in orders.iterrows():

        method = random.choices(
            PAYMENT_METHODS,
            weights=PAYMENT_WEIGHTS,
            k=1
        )[0]

        status = random.choices(
            ["Success", "Failed"],
            weights=[98, 2],
            k=1
        )[0]

        rows.append({

            "payment_id": payment_id,

            "order_id": order["order_id"],

            "payment_method": method,

            "payment_status": status

        })

        payment_id += 1

    return pd.DataFrame(rows)


if __name__ == "__main__":

    df = generate_payments()

    print(df.head())

    print(f"\nTotal Payments : {len(df)}")

    df.to_csv("../DATA/payments.csv", index=False)

    print("payments.csv generated successfully!")