# 🚗 IoT Vehicle Tracking & Theft Prevention System

## 📌 Overview
This project is a **real-time IoT-based Vehicle Tracking and Theft Prevention System** built using Python and Streamlit.  
It simulates multiple vehicles moving on real routes, monitors their health, detects theft conditions, and visualizes everything on an interactive dashboard.

The system is designed as an **industry-level fleet management prototype** similar to systems used in logistics and ride-sharing companies.

---

## 🎯 Problem Statement
Vehicle theft and lack of real-time monitoring are major issues in logistics and transportation industries.  
This system provides a **smart monitoring solution** to track vehicles, detect anomalies, and raise alerts in real time.

---

## ⚙️ Features

- 🚗 Multi-vehicle tracking system (5 vehicles simulated)
- 📍 Real-time GPS location simulation
- 🗺 Interactive live map (Folium)
- 🚨 Theft detection & alert generation
- 📊 Vehicle health monitoring (fuel, battery, temperature)
- 📈 Analytics dashboard using Plotly
- 📄 PDF report generation
- 📂 CSV data logging
- 🎛 Vehicle-wise filtering system
- 🔥 Risk scoring system (Safe / Warning / Critical)

---

## 🏗 System Architecture


GPS Simulator → Tracker Engine → Geofence Check → Theft Detection → Data Logger → Streamlit Dashboard


---

## 🧠 Tech Stack

- Python 🐍
- Streamlit 📊
- Pandas 📁
- Folium 🗺
- Plotly 📈
- ReportLab 📄

---

## 📁 Project Structure

```

IoT-Vehicle-Tracking-Theft-Prevention-System/

│
├── app.py
│
├── src/
│   ├── simulator.py
│   ├── tracker.py
│   ├── geofence.py
│   ├── theft_engine.py
│   ├── analytics.py
│   ├── health_monitor.py
│   ├── alerts.py
│   ├── report_generator.py
│   ├── data_logger.py
│   └── config.py
│
├── dashboard/
│    |
      app.py
│
├── data/
│   ├── vehicle_history.csv
│   ├── alerts.csv
│   └── analytics.csv
│
├── reports/
│
├── images/
│
├── docs/
│
├── requirements.txt
└── README.md

🚀 How to Run
1️⃣ Clone Repository
git clone https://github.com/your-username/IoT-Vehicle-Tracking-Theft-Prevention-System.git
cd IoT-Vehicle-Tracking-Theft-Prevention-System
2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Run Simulation
python app.py
5️⃣ Run Dashboard
streamlit run dashboard/app.py

📊 Dashboard Modules
📌 Fleet Overview (KPIs)
🗺 Live Vehicle Map
📈 Analytics (Speed, Risk Trends)
🚨 Alerts Center
📄 Report Generation

📸 Sample Output
Live tracking map with vehicle markers
Risk-based color coding (Green / Orange / Red)
Real-time analytics charts
Theft alert logs

🔮 Future Improvements
AI-based theft prediction model 🤖
Real GPS hardware integration (ESP32 + GSM)
Real-time cloud database (Firebase / AWS IoT)
Mobile application dashboard 📱
Driver authentication system
👨‍💻 Author

Developed by: Arshdeep Kaur
B.Tech Computer Science Student
IoT + AI + Embedded Systems Enthusiast

⭐ If you like this project

Give a ⭐ on the repository and connect on LinkedIn!
