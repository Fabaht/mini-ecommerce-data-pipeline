import pandas as pd
import logging

logging.basicConfig(filename="logs/pipeline.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

df = pd.read_csv("data/raw_data.csv")

row_count = len(df)

logging.info(f"Extract completed - {row_count} rows extracted")