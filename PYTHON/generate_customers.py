import random
import pandas as pd
from faker import Faker

fake = Faker("en_IN")

CITY_STATE = [
    ("New Delhi", "Delhi"),
    ("Mumbai", "Maharashtra"),
    ("Bengaluru", "Karnataka"),
    ("Hyderabad", "Telangana"),
    ("Chennai", "Tamil Nadu"),
    ("Kolkata", "West Bengal"),
    ("Pune", "Maharashtra"),
    ("Ahmedabad", "Gujarat"),
    ("Jaipur", "Rajasthan"),
    ("Lucknow", "Uttar Pradesh"),
    ("Chandigarh", "Chandigarh"),
    ("Indore", "Madhya Pradesh"),
    ("Bhopal", "Madhya Pradesh"),
    ("Kochi", "Kerala"),
    ("Surat", "Gujarat"),
    ("Patna", "Bihar"),
    ("Nagpur", "Maharashtra"),
    ("Bhubaneswar", "Odisha"),
    ("Guwahati", "Assam"),
    ("Noida", "Uttar Pradesh")
]


def generate_customers(num_customers=1000):

    rows = []

    for customer_id in range(1, num_customers + 1):

        city, state = random.choice(CITY_STATE)

        gender = random.choice(["Male", "Female"])

        rows.append({
            "customer_id": customer_id,
            "customer_name": fake.name(),
            "gender": gender,
            "age": random.randint(18, 70),
            "city": city,
            "state": state
        })

    return pd.DataFrame(rows)


if __name__ == "__main__":

    df = generate_customers()

    print(df.head())

    df.to_csv("../DATA/customers.csv", index=False)

    print(f"\nTotal Customers : {len(df)}")
    print("customers.csv generated successfully!")