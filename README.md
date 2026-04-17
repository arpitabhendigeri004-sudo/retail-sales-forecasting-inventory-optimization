# 🛒 Retail Sales Forecasting & Inventory Optimization System

## 📌 Project Overview

This project is an end-to-end **Retail Analytics System** that predicts product demand and optimizes inventory decisions using Machine Learning and Time Series techniques.

It simulates how modern retail companies make **data-driven decisions** to avoid stockouts, reduce excess inventory, and improve profitability.

---

## 🎯 Problem Statement

Retail businesses often face:

* ❌ Stockouts → Lost sales & poor customer experience
* ❌ Overstocking → High holding cost
* ❌ Poor demand planning → Inefficient operations

---

## 💡 Solution

This system:

* 📈 Forecasts product demand using:

  * Random Forest (Machine Learning)
  * ARIMA (Time Series)

* 📦 Optimizes inventory using:

  * Safety Stock
  * Reorder Point (ROP)
  * Economic Order Quantity (EOQ)

* 📊 Provides an interactive dashboard for decision-making

---

## 🛠️ Tech Stack

| Category      | Tools               |
| ------------- | ------------------- |
| Language      | Python              |
| Data          | Pandas, NumPy       |
| Visualization | Matplotlib          |
| ML Models     | Scikit-learn        |
| Time Series   | Statsmodels (ARIMA) |
| Dashboard     | Streamlit           |

---

## 🏗️ Project Architecture

```
Data Collection
      ↓
Data Cleaning
      ↓
Exploratory Data Analysis (EDA)
      ↓
Feature Engineering
      ↓
Forecasting Model (RF + ARIMA)
      ↓
Inventory Optimization (SS, ROP, EOQ)
      ↓
Dashboard (Streamlit)
```

---

## 📊 Key Features

* ✅ Sales Forecasting using ML + Time Series
* ✅ Inventory Optimization Logic
* ✅ EOQ, Safety Stock & Reorder Point Calculation
* ✅ Interactive Dashboard (Streamlit)
* ✅ Simulated Retail Dataset
* ✅ Business-ready Insights

---

## 📁 Project Structure

```
Retail-Sales-Forecasting/
│
├── app/
│   └── app.py                # Streamlit dashboard
│
├── data/
│   ├── generate_data.py      # Synthetic dataset generator
│   └── raw_sales.csv         # Dataset
│
├── src/
│   ├── data_loader.py
│   ├── features.py
│   ├── model.py
│   ├── forecast.py
│   └── inventory.py
│
├── notebooks/
│   └── eda.ipynb
│
├── images/
│   ├── final_dashboard.png
│   ├── forecast_vs_rop.png
│
├── outputs/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run the Project

### 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/retail-sales-forecasting-inventory-optimization.git
cd retail-sales-forecasting-inventory-optimization
```

---

### 2️⃣ Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux
```

---

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Generate Dataset

```
python data/generate_data.py
```

---

### 5️⃣ Run Backend Pipeline

```
python main.py
```

---

### 6️⃣ Run Dashboard

```
streamlit run app/app.py
```

---

## 📸 Screenshots

### 📊 Dashboard

![Dashboard](images/final_dash<img width="960" height="540" alt="ss3" src="https://github.com/user-attachments/assets/17b18d73-e12d-4af9-bfa7-7bd03185725c" />
<img width="960" height="540" alt="ss2" src="https://github.com/user-attachments/assets/e2041d42-6c92-4139-86a8-1a79aa2528ab" />
<img width="960" height="540" alt="ss1" src="https://github.com/user-attachments/assets/c985cb30-4c3c-4523-91a7-3b477f9fecee" />
board.png)

### 📈 Forecast vs Reorder Point

![Forecast](images/forecast_vs_rop.<img width="960" height="540" alt="ss2" src="https://github.com/user-attachments/assets/d2a989b6-b162-4414-b9cf-ffd5d7d6a793" />
png)

---

## 📦 Sample Output

| Metric          | Value |
| --------------- | ----- |
| Forecast Demand | 215   |
| Safety Stock    | 15    |
| Reorder Point   | 230   |
| EOQ             | 762   |
| Order Quantity  | 762   |

---

## 📈 Business Impact

* 📉 Reduces stockouts
* 💰 Optimizes inventory cost
* 📊 Improves demand planning
* 🚀 Enhances decision-making

---

## 🎓 Learning Outcomes

* Time Series Forecasting
* Machine Learning (Random Forest)
* Feature Engineering for Temporal Data
* Inventory Optimization Techniques
* Dashboard Development (Streamlit)
* End-to-End Data Science Pipeline

---

## 🔮 Future Improvements

* Multi-store forecasting
* Product-level deep learning models
* Real-time data pipeline
* API integration (FastAPI)
* Cloud deployment
* Demand forecasting with external factors (weather, promotions)

---

## 👩‍💻 Author

**Your Name**
📧 Email: [arpitabhendigeri.004@gmail.com]
🔗 LinkedIn:[linkedin.com/in/arpita-bhendigeri-774a582a2](https://www.linkedin.com/in/arpita-bhendigeri-774a582a2/)

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share your feedback!
