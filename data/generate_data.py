import pandas as pd
import numpy as np

np.random.seed(42)

dates = pd.date_range(start="2022-01-01", periods=730)

data = []

for store in range(1, 4):
    for item in range(1, 6):
        base = np.random.randint(20, 50)
        
        for date in dates:
            seasonality = 10*np.sin(date.dayofyear/365*2*np.pi)
            demand = base + seasonality + np.random.normal(0,5)
            
            data.append([store, item, date, max(0, int(demand))])

df = pd.DataFrame(data, columns=["store_id","item_id","date","qty_sold"])
df.to_csv("data/raw_sales.csv", index=False)

print("Dataset Created ✅")