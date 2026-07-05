import pandas as pd


def generate_categories():
    """
    Generate the categories master table.
    """

    categories = [
        "Electronics",
        "Furniture",
        "Grocery",
        "Fashion",
        "Sports",
        "Books",
        "Beauty",
        "Home Decor",
        "Kitchen",
        "Toys",
        "Stationery",
        "Appliances",
        "Health",
        "Automotive",
        "Pet Supplies",
        "Jewellery",
        "Footwear",
        "Baby Care",
        "Music",
        "Garden"
    ]

    rows = []

    for category_id, category_name in enumerate(categories, start=1):
        rows.append({
            "category_id": category_id,
            "category_name": category_name
        })

    df = pd.DataFrame(rows)

    return df


if __name__ == "__main__":

    df = generate_categories()

    print(df)

    df.to_csv("../DATA/categories.csv", index=False)

    print(f"\nTotal Categories : {len(df)}")
    print("categories.csv generated successfully!")