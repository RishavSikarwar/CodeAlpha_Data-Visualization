"""
TASK 3: DATA VISUALIZATION
============================
Transforms raw sales data into clear, insight-driven charts using
Matplotlib and Seaborn. Each chart is designed to answer a specific
business question, and a final combined dashboard tells the full story.

Run:
    python visualize_data.py
(Run generate_dataset.py first if data/sales_data.csv doesn't exist)
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(__file__)
DATA_FILE = os.path.join(BASE_DIR, "data", "sales_data.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

sns.set_theme(style="whitegrid")


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_FILE, parse_dates=["order_date"])
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df


# ---------- Individual charts (each answers one business question) ----------

def chart_revenue_trend(df: pd.DataFrame):
    """Q: How does revenue change over the year?"""
    monthly = df.groupby("month")["revenue"].sum()
    plt.figure(figsize=(10, 5))
    plt.plot(monthly.index, monthly.values, marker="o", color="#2563eb", linewidth=2)
    plt.title("Monthly Revenue Trend (2024)", fontsize=14, weight="bold")
    plt.xlabel("Month")
    plt.ylabel("Revenue (₹)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    out = os.path.join(OUTPUT_DIR, "revenue_trend.png")
    plt.savefig(out, dpi=150)
    plt.close()
    print(f"Saved: {out}")


def chart_category_revenue(df: pd.DataFrame):
    """Q: Which product category earns the most?"""
    cat_revenue = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    sns.barplot(x=cat_revenue.values, y=cat_revenue.index, hue=cat_revenue.index,
                palette="viridis", legend=False)
    plt.title("Total Revenue by Category", fontsize=14, weight="bold")
    plt.xlabel("Revenue (₹)")
    plt.ylabel("Category")
    plt.tight_layout()
    out = os.path.join(OUTPUT_DIR, "category_revenue.png")
    plt.savefig(out, dpi=150)
    plt.close()
    print(f"Saved: {out}")


def chart_region_comparison(df: pd.DataFrame):
    """Q: Which region performs best, and how consistent is it?"""
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x="region", y="revenue", hue="region", palette="Set2", legend=False)
    plt.title("Revenue Distribution by Region", fontsize=14, weight="bold")
    plt.xlabel("Region")
    plt.ylabel("Order Revenue (₹)")
    plt.tight_layout()
    out = os.path.join(OUTPUT_DIR, "region_comparison.png")
    plt.savefig(out, dpi=150)
    plt.close()
    print(f"Saved: {out}")


def chart_category_region_heatmap(df: pd.DataFrame):
    """Q: Which category sells best in which region?"""
    pivot = df.pivot_table(values="revenue", index="category", columns="region", aggfunc="sum")
    plt.figure(figsize=(8, 5))
    sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlOrRd", cbar_kws={"label": "Revenue (₹)"})
    plt.title("Category vs Region Revenue Heatmap", fontsize=14, weight="bold")
    plt.tight_layout()
    out = os.path.join(OUTPUT_DIR, "category_region_heatmap.png")
    plt.savefig(out, dpi=150)
    plt.close()
    print(f"Saved: {out}")


def chart_price_vs_quantity(df: pd.DataFrame):
    """Q: Does a higher price reduce quantity sold?"""
    plt.figure(figsize=(7, 6))
    sns.scatterplot(data=df, x="unit_price", y="quantity", hue="category", alpha=0.6)
    plt.title("Unit Price vs Quantity Sold", fontsize=14, weight="bold")
    plt.xlabel("Unit Price (₹)")
    plt.ylabel("Quantity Sold")
    plt.tight_layout()
    out = os.path.join(OUTPUT_DIR, "price_vs_quantity.png")
    plt.savefig(out, dpi=150)
    plt.close()
    print(f"Saved: {out}")


# ---------- Combined dashboard (the "data story" view) ----------

def build_dashboard(df: pd.DataFrame):
    """Combines the key insights into a single dashboard image."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Sales Performance Dashboard — 2024", fontsize=18, weight="bold")

    # 1. Revenue trend
    monthly = df.groupby("month")["revenue"].sum()
    axes[0, 0].plot(monthly.index, monthly.values, marker="o", color="#2563eb")
    axes[0, 0].set_title("Monthly Revenue Trend")
    axes[0, 0].tick_params(axis="x", rotation=45)

    # 2. Category revenue
    cat_revenue = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    sns.barplot(x=cat_revenue.values, y=cat_revenue.index, hue=cat_revenue.index,
                palette="viridis", legend=False, ax=axes[0, 1])
    axes[0, 1].set_title("Revenue by Category")

    # 3. Region boxplot
    sns.boxplot(data=df, x="region", y="revenue", hue="region", palette="Set2",
                legend=False, ax=axes[1, 0])
    axes[1, 0].set_title("Revenue Distribution by Region")

    # 4. Heatmap
    pivot = df.pivot_table(values="revenue", index="category", columns="region", aggfunc="sum")
    sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlOrRd", ax=axes[1, 1], cbar=False)
    axes[1, 1].set_title("Category vs Region")

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    out = os.path.join(OUTPUT_DIR, "dashboard.png")
    plt.savefig(out, dpi=150)
    plt.close()
    print(f"Saved: {out}")


def print_insights(df: pd.DataFrame):
    print("\n--- KEY INSIGHTS ---")
    top_cat = df.groupby("category")["revenue"].sum().idxmax()
    top_region = df.groupby("region")["revenue"].sum().idxmax()
    best_month = df.groupby("month")["revenue"].sum().idxmax()
    print(f"Top-earning category   : {top_cat}")
    print(f"Best-performing region : {top_region}")
    print(f"Highest revenue month  : {best_month}")
    print(f"Total revenue (2024)   : ₹{df['revenue'].sum():,.0f}")
    print("-" * 30)


if __name__ == "__main__":
    df = load_data()
    print_insights(df)
    chart_revenue_trend(df)
    chart_category_revenue(df)
    chart_region_comparison(df)
    chart_category_region_heatmap(df)
    chart_price_vs_quantity(df)
    build_dashboard(df)
    print("\nAll visuals saved in the 'output' folder.")
