import pandas as pd
import logging

logging.basicConfig(filename="logs/pipeline.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

df = pd.read_csv("data/raw_data.csv")

df = df.drop_duplicates()

df = df[df["quantity"] > 0]
df = df[df["price"] > 0]

df["order_date"] = pd.to_datetime(df["order_date"])

df["total_amount"] = df["quantity"] * df["price"]

df.to_csv("data/processed_data.csv", index=False)

row_count = len(df)

logging.info(f"Transform completed - {row_count} rows extracted")


