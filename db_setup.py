import os
import sqlite3
import pandas as pd

csv_path= os.path.join("data", "DataCoSupplyChainDataset.csv")
db_path= os.path.join("data", "supply_chain.db")

print("CSV dosyası okunuyor.")
df= pd.read_csv(csv_path, encoding="latin1")

df.columns= (
    df.columns.str.strip()
    .str.lower()
    .str.replace("(","", regex=False)
    .str.replace(")","", regex=False)
    .str.replace(" ", "_")
    .str.replace("-", "_", regex=False)

)

conn= sqlite3.connect(db_path)
df.to_sql("shipments", conn, if_exists="replace", index=False)
conn.close()


print(f"Başarılı toplam {len(df):} satır veri tabanına aktarıldı.")



