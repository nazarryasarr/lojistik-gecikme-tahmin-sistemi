import os
import sqlite3
import pandas as pd

db_path= os.path.join("data", "supply_chain.db")
sql_path= os.path.join("sql", "kpi_queries.sql")

with open(sql_path, "r", encoding="utf-8") as file:
    query= file.read()


conn=sqlite3.connect(db_path)
df_result= pd.read_sql_query(query, conn)
conn.close()

print( "Taşıma moduna göre gecikme analizi:")
print(df_result.to_string(index=False))
