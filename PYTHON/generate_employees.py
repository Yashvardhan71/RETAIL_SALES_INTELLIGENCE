import random
import pandas as pd
from faker import Faker

fake = Faker("en_IN")

DESIGNATIONS = (
    ["Store Manager"] +
    ["Supervisor"] * 2 +
    ["Sales Executive"] * 7
)


def generate_employees():

    rows = []
    employee_id = 1

    for store_id in range(1, 21):

        designations = DESIGNATIONS.copy()
        random.shuffle(designations)

        for designation in designations:

            rows.append({
                "employee_id": employee_id,
                "employee_name": fake.name(),
                "designation": designation,
                "store_id": store_id
            })

            employee_id += 1

    return pd.DataFrame(rows)


if __name__ == "__main__":

    df = generate_employees()

    print(df.head())

    df.to_csv("../DATA/employees.csv", index=False)

    print(f"\nTotal Employees : {len(df)}")
    print("employees.csv generated successfully!")