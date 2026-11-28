import os
import sqlite3
import pandas as pd

db_path= os.path.join("data", "supply_chain.db")
conn= sqlite3.connect(db_path)

selected_columns=[
    "type",
    "days_for_shipment_scheduled",
    "customer_segment",
    "market",
    "category_name",
    "sales",
    "department_name",
    "order_item_quantity",
    "order_item_discount_rate",
    "shipping_mode",
    "order_region",
    "late_delivery_risk",
    "order_date_dateorders",


]

query= f"SELECT {','.join(selected_columns)} FROM shipments;"
df=pd.read_sql_query(query,conn)
conn.close()

df["order_date"]= pd.to_datetime(df["order_date_dateorders"])
df["order_hour"]= df["order_date"].dt.hour
df["order_dayofweek"]=df["order_date"].dt.dayofweek
df["order_month"]=df["order_date"].dt.month

df= df.drop(columns=["order_date_dateorders", "order_date"])

df=df.dropna()
output_path=os.path.join("data","clean_shipments.csv")
df.to_csv(output_path,index=False)


print(f"Temizlenmiş veriniz hazır toplam {len(df)} satır ve {len(df.columns)} sütundan oluştu")
print(f"Yeni sütunlar:", list(df.columns))
