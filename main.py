from src.data_loader import load_data, clean_data
from src.features import create_features
from src.model import train_rf
from src.forecast import forecast_rf
from src.inventory import inventory_policy

df = load_data("data/raw_sales.csv")
df = clean_data(df)
df = create_features(df)

X = df[["lag_1","lag_7","rolling_mean","day"]]
y = df["qty_sold"]

model = train_rf(X, y)

forecast = forecast_rf(model, X.tail(30))

result = inventory_policy(forecast, on_hand=100)

print(result)
import pandas as pd

output_df = pd.DataFrame([result])
output_df.to_csv("outputs/inventory_results.csv", index=False)

print("✅ Results saved to outputs/")
import matplotlib.pyplot as plt

plt.figure(figsize=(10,5))
plt.plot(forecast, label="Forecast")
plt.axhline(result["reorder_point"], color='r', linestyle='--', label="ROP")
plt.legend()
plt.title("Forecast vs Reorder Point")
plt.savefig("images/forecast_vs_rop.png")
plt.show()