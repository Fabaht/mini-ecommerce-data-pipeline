import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("reports", exist_ok=True)

conn = sqlite3.connect("data/ecommerce.db")

sql_folder = "analytics"

for file in os.listdir(sql_folder):
    if file.endswith(".sql"):
        path = os.path.join(sql_folder, file)
        with open(path) as f:
            query = f.read()

        df = pd.read_sql(query, conn)

        if df.empty:
            continue
    
        plt.figure()

        x = df.columns[0]
        y = df.columns[1]

        plt.bar(df[x], df[y])

        output = f"reports/{file.replace('.sql', '.png')}"

        plt.tight_layout()
        plt.savefig(output)
        plt.close()

        print(f"Generated report: {output}")

conn.close()