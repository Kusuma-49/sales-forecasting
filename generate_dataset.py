import pandas as pd
import numpy as np
import os

np.random.seed(42)

rows = []

for i in range(500):
    units = np.random.randint(1,30)
    price = np.random.randint(2000,60000)

    rows.append([
        f"2025-{np.random.randint(1,13):02d}-{np.random.randint(1,29):02d}",
        np.random.choice(["Laptop","Mobile","Tablet"]),
        np.random.choice(["North","South","East","West"]),
        f"C{i+1}",
        units,
        price,
        units*price,
        np.random.randint(50,500),
        np.random.randint(2,10),
        np.random.randint(200,1000),
        np.random.randint(20,100)
    ])

df = pd.DataFrame(rows, columns=[
    "Date","Product","Region","Customer_ID",
    "Units_Sold","Price","Revenue",
    "Inventory","Lead_Time",
    "Order_Cost","Holding_Cost"
])

os.makedirs("data/raw", exist_ok=True)

df.to_csv(
    "data/raw/sample_sales.csv",
    index=False
)

print("Dataset Created")