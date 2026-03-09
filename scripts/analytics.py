import sqlite3
import pandas as pd
import os

conn = sqlite3.connect("data/ecommerce.db")

sql_folder = "analytics"

for file in os.listdir(sql_folder):

    if file.endswith(".sql"):

        path = os.path.join(sql_folder, file)

        with open(path) as f:
            query = f.read()

        df = pd.read_sql(query, conn)

        print(f"\nResults for {file}:")
        print(df)

conn.close()