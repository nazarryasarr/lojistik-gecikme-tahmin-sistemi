import os
import sqlite3
import pandas as pd

db_path= os.path.join("data", "supply_chain.db")
conn= sqlite3.connect(db_path)

df_sample= pd.read_sql_query("SELECT * FROM shipments LIMIT 1;", conn)
conn.close()

for i, col in  enumerate(df_sample.columns,1):
    print(f"{i:2d}.{col}")

    