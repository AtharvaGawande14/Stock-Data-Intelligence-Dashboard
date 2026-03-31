## 📊 Stock Data Intelligence Dashboard

A mini financial data platform that fetches, processes, and visualizes stock market data using Python, Flask, and Chart.js.

---

## 📸 Dashboard Preview

![Reliance Chart](reliance_chart.png)

---

## 🚀 Features

* 📥 Fetch real-time stock data using yfinance
* 🔄 Data cleaning and processing using Pandas
* 📈 REST APIs built with Flask
* 📊 Interactive chart visualization using Chart.js
* 📉 Custom metrics:

  * Daily Return
  * 7-Day Moving Average
  * Volatility Score

---

## 🧩 API Endpoints

### 🔹 Get Companies

GET /companies

### 🔹 Get Stock Data (Last 30 Days)

GET /data/<symbol>

### 🔹 Get Summary

GET /summary/<symbol>

### 🔹 Compare Stocks (Bonus)

GET /compare?symbol1=INFY.NS&symbol2=TCS.NS

---

## ⚙️ Tech Stack

* Python
* Flask
* Pandas
* yfinance
* Chart.js

---

## ▶️ How to Run

1. Clone the repository

2. Install dependencies:
   pip install -r requirements.txt

3. Run the server:
   python app.py

4. Open in browser:
   http://127.0.0.1:5000/

---

## 📊 Project Workflow

User clicks company →
Frontend (HTML + JS) sends request →
Flask API processes request →
Pandas handles data & calculations →
JSON response returned →
Chart.js displays graph

---

## 💡 Key Learnings

* Handling real-world financial data
* Building REST APIs using Flask
* Data transformation using Pandas
* Connecting backend with frontend
* Visualizing data effectively

---

## 📌 Future Improvements

* Add stock comparison chart
* Add filters (30 / 90 days)
* Deploy on cloud (Render / Oracle)
* Add basic ML prediction model

---

## 👨‍💻 Author

Atharva Gawande
