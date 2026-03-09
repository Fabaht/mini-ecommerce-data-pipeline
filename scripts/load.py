import pandas as pd
import sqlite3 
import logging

logging.basicConfig(filename="logs/pipeline.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

try:
    df = pd.read_csv("data/processed_data.csv")

    df["total_amount"] = df["quantity"] * df["price"]

    conn = sqlite3.connect("data/ecommerce.db")

    df.to_sql("orders", conn, if_exists="replace", index=False)

    conn.close()

    row_count = len(df)

    logging.info(f"Load completed - {row_count} rows loaded into database")
    
except Exception as e:
    logging.error(f"Load failed: {e}")
    raise