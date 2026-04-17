import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd

from src.data_loader import load_data, clean_data
from src.features import create_features
from src.model import train_rf
from src.forecast import forecast_rf
from src.inventory import inventory_policy

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(page_title="Retail AI Dashboard", layout="wide")

st.title("🛒 Retail Sales Forecasting & Inventory Optimization")

# -------------------------
# LOAD DATA
# -------------------------
df = load_data("data/raw_sales.csv")
df = clean_data(df)
df = create_features(df)

# -------------------------
# SIDEBAR
# -------------------------
st.sidebar.header("🔧 Controls")

store = st.sidebar.selectbox("Select Store", df["store_id"].unique())
item = st.sidebar.selectbox("Select Item", df["item_id"].unique())
on_hand = st.sidebar.number_input("Current Stock", min_value=0, value=100)

# -------------------------
# FILTER DATA
# -------------------------
subset = df[(df["store_id"] == store) & (df["item_id"] == item)]

X = subset[["lag_1","lag_7","rolling_mean_7","day","month"]]
y = subset["qty_sold"]

# -------------------------
# MODEL + FORECAST
# -------------------------
model = train_rf(X, y)
forecast = forecast_rf(model, X.tail(30))

result = inventory_policy(forecast, on_hand)

# -------------------------
# KPI CARDS
# -------------------------
st.subheader("📊 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Forecast Demand (Lead Time)", f"{result['forecast_demand_lead_time']:.1f}")
col2.metric("Safety Stock", f"{result['safety_stock']:.1f}")
col3.metric("Reorder Point", f"{result['reorder_point']:.1f}")
col4.metric("Order Quantity", f"{result['order_quantity']:.1f}")

# -------------------------
# FORECAST GRAPH
# -------------------------
st.subheader("📈 Demand Forecast (Next 30 Days)")
st.line_chart(forecast)

# -------------------------
# INVENTORY DETAILS TABLE
# -------------------------
st.subheader("📦 Inventory Details")

result_df = pd.DataFrame([result])
st.dataframe(result_df)

# -------------------------
# ALERT LOGIC
# -------------------------
if on_hand < result["reorder_point"]:
    st.error("⚠️ Reorder Required Immediately!")
else:
    st.success("✅ Stock Level is Safe")