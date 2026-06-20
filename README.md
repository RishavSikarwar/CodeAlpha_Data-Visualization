# Task 3: Data Visualization — Sales Performance Dashboard

## Topic
Transform raw sales data into clear, decision-supporting visuals using
**Matplotlib** and **Seaborn**. Each chart is designed to answer one
specific business question, and a combined dashboard tells the full story.

## Folder Structure
```
task3-data-visualization/
├── generate_dataset.py   -> Creates a realistic synthetic sales dataset
├── visualize_data.py     -> Builds all charts + the combined dashboard
├── data/
│   └── sales_data.csv         (1,200 rows: orders across 2024)
└── output/
    ├── revenue_trend.png
    ├── category_revenue.png
    ├── region_comparison.png
    ├── category_region_heatmap.png
    ├── price_vs_quantity.png
    └── dashboard.png          (all 4 key charts combined)
```

## Dataset
`sales_data.csv` contains 1,200 simulated orders across 2024 with columns:
`order_id, order_date, category, product, region, unit_price, quantity, revenue`.
4 categories (Electronics, Clothing, Home & Kitchen, Beauty) across
4 regions (North, South, East, West), with a built-in festive-season
revenue boost in Nov–Dec — similar to real retail seasonality.

> In a real project, replace `generate_dataset.py`'s output with your own
> CSV (company sales export, Kaggle dataset, etc.) — just keep the same
> column names, or adjust `visualize_data.py` accordingly.

## Charts & the Questions They Answer
| Chart | Business Question |
|---|---|
| `revenue_trend.png` | How does revenue change month to month? |
| `category_revenue.png` | Which category earns the most? |
| `region_comparison.png` | Which region performs best and most consistently? |
| `category_region_heatmap.png` | Which category sells best in which region? |
| `price_vs_quantity.png` | Does price affect how much is sold? |
| `dashboard.png` | All key insights combined into one story |

## How to Run

### 1. Install dependencies (one time)
```bash
pip install pandas matplotlib seaborn
```

### 2. Generate the dataset
```bash
cd task3-data-visualization
python generate_dataset.py
```

### 3. Build the visuals
```bash
python visualize_data.py
```
This prints key insights in the terminal and saves 6 PNG charts to `output/`.

## Key Insights (from the generated sample data)
- Electronics is the top-earning category by a wide margin.
- The West region performs best overall.
- Revenue spikes sharply in November–December (festive season effect).
- Higher-priced items (mostly Electronics) sell in lower quantities —
  a classic price-vs-volume tradeoff.

## Portfolio Tip
For a stronger portfolio piece, swap in a real dataset (e.g. a Kaggle
retail/e-commerce dataset) and write a short narrative paragraph per chart
explaining the "so what" — i.e. what decision this insight should drive.
