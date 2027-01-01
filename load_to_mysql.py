"""
Load the Olist CSV files into MySQL.

Before running:
  1. Create the database in MySQL:      CREATE DATABASE olist;
  2. pip install pandas sqlalchemy pymysql
  3. Put your MySQL username and password in DB_URL below (or set the DB_URL environment variable).

Run:  python load_to_mysql.py
"""
import os
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.types import String

DATA_DIR = Path(os.getenv("DATA_DIR", "data"))
DB_URL = os.getenv("DB_URL", "mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/olist")

# table name -> csv file
FILES = {
    "orders": "olist_orders_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
}

# columns that hold dates/times (so MySQL stores them as DATETIME, not text)
DATE_COLS = {
    "orders": ["order_purchase_timestamp", "order_approved_at", "order_delivered_carrier_date",
               "order_delivered_customer_date", "order_estimated_delivery_date"],
    "order_items": ["shipping_limit_date"],
    "reviews": ["review_creation_date", "review_answer_timestamp"],
}

# (table, column) pairs to index so joins on 100k+ rows run fast
INDEXES = [
    ("orders", "order_id"), ("orders", "customer_id"),
    ("customers", "customer_id"), ("customers", "customer_unique_id"),
    ("order_items", "order_id"), ("order_items", "product_id"), ("order_items", "seller_id"),
    ("payments", "order_id"), ("reviews", "order_id"),
    ("products", "product_id"), ("products", "product_category_name"),
    ("sellers", "seller_id"), ("category_translation", "product_category_name"),
]


STRING_KEYS = {"order_id", "customer_id", "customer_unique_id", "product_id", "seller_id", "review_id",
               "product_category_name", "product_category_name_english"}


def key_column_types(df):
    """Make id / name-key columns VARCHAR (not TEXT) so MySQL can index them."""
    return {c: String(100) for c in df.columns if c in STRING_KEYS}


def prepare(table, path):
    """Read one CSV and convert its date columns."""
    df = pd.read_csv(path, parse_dates=DATE_COLS.get(table, []))
    return df


def main():
    engine = create_engine(DB_URL)
    for table, filename in FILES.items():
        path = DATA_DIR / filename
        df = prepare(table, path)
        df.to_sql(table, engine, if_exists="replace", index=False,
                  dtype=key_column_types(df), chunksize=1000)
        print(f"loaded {table:<22} {len(df):>8,} rows")

    with engine.begin() as conn:
        for table, col in INDEXES:
            try:
                conn.execute(text(f"CREATE INDEX idx_{table}_{col} ON {table} ({col})"))
            except Exception as err:  # index may already exist
                print(f"index on {table}.{col} skipped: {err}")
    print("Done. Now open queries.sql in MySQL Workbench and run the queries one by one.")


if __name__ == "__main__":
    main()
