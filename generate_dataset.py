"""
Generates a realistic synthetic sales dataset for visualization practice.
(In a real-world project this CSV would come from your company's database,
a CRM export, or a public dataset like Kaggle's retail sales data.)

Run:
    python generate_dataset.py
"""

import os
import csv
import random
from datetime import date, timedelta

random.seed(42)

OUTPUT_FILE = os.path.join(os.path.dirname(__file__), "data", "sales_data.csv")

REGIONS = ["North", "South", "East", "West"]
CATEGORIES = {
    "Electronics": ["Headphones", "Smartphone", "Laptop", "Smartwatch", "Tablet"],
    "Clothing": ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Cap"],
    "Home & Kitchen": ["Blender", "Cookware Set", "Vacuum Cleaner", "Lamp", "Mattress"],
    "Beauty": ["Shampoo", "Face Cream", "Perfume", "Lipstick", "Sunscreen"],
}
PRICE_RANGE = {
    "Electronics": (1500, 60000),
    "Clothing": (300, 4000),
    "Home & Kitchen": (500, 15000),
    "Beauty": (150, 3000),
}

START_DATE = date(2024, 1, 1)
END_DATE = date(2024, 12, 31)


def random_date():
    delta = (END_DATE - START_DATE).days
    return START_DATE + timedelta(days=random.randint(0, delta))


def generate_rows(n=1200):
    rows = []
    for i in range(1, n + 1):
        category = random.choice(list(CATEGORIES.keys()))
        product = random.choice(CATEGORIES[category])
        low, high = PRICE_RANGE[category]
        price = round(random.uniform(low, high), 2)
        quantity = random.randint(1, 8)
        region = random.choice(REGIONS)
        order_date = random_date()
        # Slight seasonal boost for Electronics & Clothing in Nov-Dec (festive/sale season)
        if order_date.month in (11, 12) and category in ("Electronics", "Clothing"):
            quantity += random.randint(1, 4)
        revenue = round(price * quantity, 2)

        rows.append({
            "order_id": f"ORD{i:05d}",
            "order_date": order_date.isoformat(),
            "category": category,
            "product": product,
            "region": region,
            "unit_price": price,
            "quantity": quantity,
            "revenue": revenue,
        })
    return rows


if __name__ == "__main__":
    rows = generate_rows()
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Generated {len(rows)} rows -> {OUTPUT_FILE}")
