import pandas as pd


def generate_stores():

    stores = [

        ("Retail Hub - Delhi", "New Delhi", "Delhi"),
        ("Retail Hub - Mumbai", "Mumbai", "Maharashtra"),
        ("Retail Hub - Bengaluru", "Bengaluru", "Karnataka"),
        ("Retail Hub - Hyderabad", "Hyderabad", "Telangana"),
        ("Retail Hub - Chennai", "Chennai", "Tamil Nadu"),
        ("Retail Hub - Kolkata", "Kolkata", "West Bengal"),
        ("Retail Hub - Pune", "Pune", "Maharashtra"),
        ("Retail Hub - Ahmedabad", "Ahmedabad", "Gujarat"),
        ("Retail Hub - Jaipur", "Jaipur", "Rajasthan"),
        ("Retail Hub - Lucknow", "Lucknow", "Uttar Pradesh"),
        ("Retail Hub - Chandigarh", "Chandigarh", "Chandigarh"),
        ("Retail Hub - Indore", "Indore", "Madhya Pradesh"),
        ("Retail Hub - Bhopal", "Bhopal", "Madhya Pradesh"),
        ("Retail Hub - Kochi", "Kochi", "Kerala"),
        ("Retail Hub - Surat", "Surat", "Gujarat"),
        ("Retail Hub - Patna", "Patna", "Bihar"),
        ("Retail Hub - Nagpur", "Nagpur", "Maharashtra"),
        ("Retail Hub - Bhubaneswar", "Bhubaneswar", "Odisha"),
        ("Retail Hub - Guwahati", "Guwahati", "Assam"),
        ("Retail Hub - Noida", "Noida", "Uttar Pradesh")
    ]

    rows = []

    for store_id, (store_name, city, state) in enumerate(stores, start=1):

        rows.append({
            "store_id": store_id,
            "store_name": store_name,
            "city": city,
            "state": state
        })

    return pd.DataFrame(rows)


if __name__ == "__main__":

    df = generate_stores()

    print(df.head())

    df.to_csv("../DATA/stores.csv", index=False)

    print(f"\nTotal Stores : {len(df)}")

    print("stores.csv generated successfully!")