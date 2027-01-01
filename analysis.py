"""
Olist E-commerce Sales & Delivery Analysis
Using Pandas + Matplotlib

Run:
    python analysis.py

Folder structure:
    files/
        analysis.py
        olist_orders_dataset.csv
        olist_customers_dataset.csv
        olist_order_items_dataset.csv
        olist_order_reviews_dataset.csv
        olist_products_dataset.csv
        olist_sellers_dataset.csv
        product_category_name_translation.csv
        charts/

Outputs:
    charts/monthly_revenue.png
    charts/top_categories.png
    charts/review_by_delay.png
    findings_numbers.txt
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd


# ---------------------------------------------------------------------------
# CONFIGURATION
# ---------------------------------------------------------------------------

# Folder containing analysis.py
DATA = Path(__file__).resolve().parent

# Charts folder inside files/
CHARTS = DATA / "charts"
CHARTS.mkdir(parents=True, exist_ok=True)

# Output text file
FINDINGS = DATA / "findings_numbers.txt"

notes = []


def say(line=""):
    print(line)
    notes.append(str(line))


def heading(title):
    say()
    say("=" * 70)
    say(title)
    say("=" * 70)


# ---------------------------------------------------------------------------
# 1. LOAD DATA
# ---------------------------------------------------------------------------

heading("1. LOADING DATA")

required_files = [
    "olist_orders_dataset.csv",
    "olist_customers_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "product_category_name_translation.csv"
]

# Check that all CSV files exist
missing_files = [
    filename
    for filename in required_files
    if not (DATA / filename).is_file()
]

if missing_files:
    raise FileNotFoundError(
        f"Missing CSV files in {DATA}:\n"
        + "\n".join(missing_files)
    )

say(f"Loading CSV files from: {DATA}")

order_dates = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

orders = pd.read_csv(
    DATA / "olist_orders_dataset.csv",
    parse_dates=order_dates
)

customers = pd.read_csv(
    DATA / "olist_customers_dataset.csv"
)

items = pd.read_csv(
    DATA / "olist_order_items_dataset.csv"
)

reviews = pd.read_csv(
    DATA / "olist_order_reviews_dataset.csv",
    parse_dates=[
        "review_creation_date",
        "review_answer_timestamp"
    ]
)

products = pd.read_csv(
    DATA / "olist_products_dataset.csv"
)

sellers = pd.read_csv(
    DATA / "olist_sellers_dataset.csv"
)

translation = pd.read_csv(
    DATA / "product_category_name_translation.csv"
)

say("All CSV files loaded successfully!")


# ---------------------------------------------------------------------------
# DATA OVERVIEW
# ---------------------------------------------------------------------------

heading("2. DATA OVERVIEW")

say(
    f"orders: {len(orders):,} rows | "
    f"customers: {len(customers):,} | "
    f"order items: {len(items):,} | "
    f"reviews: {len(reviews):,} | "
    f"products: {len(products):,} | "
    f"sellers: {len(sellers):,}"
)

say(
    f"orders span "
    f"{orders.order_purchase_timestamp.min():%Y-%m-%d} "
    f"to "
    f"{orders.order_purchase_timestamp.max():%Y-%m-%d}"
)

say("\nOrder status counts:")
say(orders.order_status.value_counts().to_string())


# ---------------------------------------------------------------------------
# 2. CLEAN DATA
# ---------------------------------------------------------------------------

heading("3. DATA CLEANING")

say("Missing values in the orders table:")

say(
    orders.isna()
    .sum()[lambda s: s > 0]
    .to_string()
)


# Only delivered orders with an actual delivery date
delivered = orders[
    (orders.order_status == "delivered") &
    (orders.order_delivered_customer_date.notna())
].copy()

say(
    f"\nDelivered orders with a delivery date: "
    f"{len(delivered):,} of {len(orders):,} orders"
)


# Remove duplicate reviews
# Keep the latest review per order
n_before = len(reviews)

reviews = (
    reviews
    .sort_values("review_answer_timestamp")
    .drop_duplicates("order_id", keep="last")
)

say(
    f"Reviews: {n_before:,} rows -> "
    f"{len(reviews):,} after keeping latest review"
)


# ---------------------------------------------------------------------------
# CREATE NEW COLUMNS
# ---------------------------------------------------------------------------

day = pd.Timedelta(days=1)

# Actual delivery duration
delivered["delivery_days"] = (
    delivered.order_delivered_customer_date -
    delivered.order_purchase_timestamp
) / day


# Delivery delay compared with estimated date
delivered["delay_days"] = (
    delivered.order_delivered_customer_date -
    delivered.order_estimated_delivery_date
) / day


# True means delivered late
delivered["is_late"] = delivered.delay_days > 0


# Extract purchase month
delivered["month"] = (
    delivered.order_purchase_timestamp
    .dt.to_period("M")
)


# ---------------------------------------------------------------------------
# CALCULATE ORDER REVENUE
# ---------------------------------------------------------------------------

# Revenue excludes freight charges
order_revenue = (
    items.groupby("order_id")["price"]
    .sum()
    .rename("revenue")
)

delivered = delivered.merge(
    order_revenue,
    on="order_id",
    how="left"
)


# ---------------------------------------------------------------------------
# 3. MONTHLY REVENUE ANALYSIS
# ---------------------------------------------------------------------------

heading("4. MONTHLY REVENUE (DELIVERED ORDERS)")

monthly = (
    delivered.groupby("month")
    .agg(
        orders=("order_id", "nunique"),
        revenue=("revenue", "sum")
    )
    .reset_index()
)

monthly["month"] = monthly["month"].astype(str)

say(monthly.round(2).to_string(index=False))

say(
    "\nNote: First and last months may contain "
    "partial data."
)


# Monthly revenue chart
fig, ax = plt.subplots(figsize=(9, 4))

ax.plot(
    monthly["month"],
    monthly["revenue"],
    marker="o"
)

ax.set_title("Monthly Revenue (Delivered Orders)")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (Sum of Item Prices)")

ax.tick_params(axis="x", rotation=60)

fig.tight_layout()

fig.savefig(
    CHARTS / "monthly_revenue.png",
    dpi=150
)

plt.close(fig)


# ---------------------------------------------------------------------------
# 4. TOP PRODUCT CATEGORIES BY REVENUE
# ---------------------------------------------------------------------------

heading("5. TOP PRODUCT CATEGORIES BY REVENUE")

cat = (
    items
    .merge(
        delivered[["order_id"]],
        on="order_id"
    )
    .merge(
        products[
            ["product_id", "product_category_name"]
        ],
        on="product_id",
        how="left"
    )
    .merge(
        translation,
        on="product_category_name",
        how="left"
    )
)


# Use English category name where available
cat["category"] = (
    cat.product_category_name_english
    .fillna(cat.product_category_name)
    .fillna("unknown")
)


top_cat = (
    cat.groupby("category")
    .agg(
        revenue=("price", "sum"),
        items_sold=("order_item_id", "count")
    )
    .sort_values(
        "revenue",
        ascending=False
    )
    .head(10)
)

say(top_cat.round(2).to_string())


# Category revenue chart
fig, ax = plt.subplots(figsize=(8, 4.5))

top_cat["revenue"].sort_values().plot.barh(ax=ax)

ax.set_title("Top 10 Categories by Revenue")
ax.set_xlabel("Revenue (Sum of Item Prices)")

fig.tight_layout()

fig.savefig(
    CHARTS / "top_categories.png",
    dpi=150
)

plt.close(fig)


# ---------------------------------------------------------------------------
# 5. DELIVERY DELAY VS REVIEW SCORE
# ---------------------------------------------------------------------------

heading("6. DELIVERY DELAY VS REVIEW SCORE")

df = delivered.merge(
    reviews[
        ["order_id", "review_score"]
    ],
    on="order_id",
    how="inner"
)

say(
    f"Orders with both delivery date and review: "
    f"{len(df):,}"
)


# Compare late and on-time deliveries
late_vs_ontime = (
    df.groupby("is_late")
    .agg(
        orders=("order_id", "count"),
        avg_review=("review_score", "mean")
    )
)

late_vs_ontime.index = late_vs_ontime.index.map({
    False: "on time / early",
    True: "late"
})

say("\n" + late_vs_ontime.round(2).to_string())


say(
    f"\nShare of reviewed delivered orders "
    f"that arrived late: "
    f"{df.is_late.mean() * 100:.1f}%"
)


# Group deliveries by delay duration
df["delay_bucket"] = pd.cut(
    df.delay_days,
    bins=[
        -float("inf"),
        0,
        3,
        7,
        float("inf")
    ],
    labels=[
        "On time / early",
        "Up to 3 days late",
        "3-7 days late",
        "Over 7 days late"
    ]
)


bucket = (
    df.groupby(
        "delay_bucket",
        observed=True
    )
    .agg(
        orders=("order_id", "count"),
        avg_review=("review_score", "mean")
    )
)

say("\n" + bucket.round(2).to_string())


# Correlation analysis
corr = df["delivery_days"].corr(
    df["review_score"]
)

say(
    f"\nCorrelation between delivery_days "
    f"and review_score: {corr:.3f}"
)

say(
    "Correlation does not prove causation."
)


# Review score chart
fig, ax = plt.subplots(figsize=(7, 4))

bucket["avg_review"].plot.bar(ax=ax)

ax.set_title("Average Review Score by Delivery Delay")
ax.set_ylabel("Average Review Score (1-5)")
ax.set_xlabel("")

ax.tick_params(axis="x", rotation=20)

fig.tight_layout()

fig.savefig(
    CHARTS / "review_by_delay.png",
    dpi=150
)

plt.close(fig)


# ---------------------------------------------------------------------------
# 6. REPEAT CUSTOMER ANALYSIS
# ---------------------------------------------------------------------------

heading("7. REPEAT CUSTOMERS")

# customer_unique_id identifies a customer
# across multiple orders

per_person = (
    delivered
    .merge(
        customers[
            ["customer_id", "customer_unique_id"]
        ],
        on="customer_id"
    )
    .groupby("customer_unique_id")["order_id"]
    .nunique()
)


say(
    f"Unique customers with delivered orders: "
    f"{len(per_person):,}"
)

say(
    f"Customers with 2+ orders: "
    f"{(per_person > 1).sum():,} "
    f"({(per_person > 1).mean() * 100:.2f}%)"
)


# ---------------------------------------------------------------------------
# 7. TOP SELLERS BY STATE
# ---------------------------------------------------------------------------

heading(
    "8. TOP 3 SELLERS IN EACH OF THE "
    "5 BIGGEST SELLER STATES"
)


seller_rev = (
    items
    .merge(
        delivered[["order_id"]],
        on="order_id"
    )
    .merge(
        sellers[
            ["seller_id", "seller_state"]
        ],
        on="seller_id"
    )
    .groupby(
        ["seller_state", "seller_id"],
        as_index=False
    )["price"]
    .sum()
    .rename(
        columns={"price": "revenue"}
    )
)


# Rank sellers within each state
seller_rev["rank_in_state"] = (
    seller_rev
    .groupby("seller_state")["revenue"]
    .rank(
        method="min",
        ascending=False
    )
    .astype(int)
)


# Find 5 states with highest revenue
top_states = (
    seller_rev
    .groupby("seller_state")["revenue"]
    .sum()
    .nlargest(5)
    .index
)


# Select top 3 sellers per state
top3 = (
    seller_rev[
        seller_rev.seller_state.isin(top_states) &
        (seller_rev.rank_in_state <= 3)
    ]
    .sort_values(
        ["seller_state", "rank_in_state"]
    )
)

say(top3.round(2).to_string(index=False))


# ---------------------------------------------------------------------------
# SAVE FINDINGS
# ---------------------------------------------------------------------------

FINDINGS.write_text(
    "\n".join(notes),
    encoding="utf-8"
)


print("\n" + "=" * 70)
print("ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 70)

print(f"\nCharts saved in: {CHARTS}")
print(f"Findings saved in: {FINDINGS}")