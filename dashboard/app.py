import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))

import streamlit as st
import pandas as pd
import folium
import os
import plotly.express as px

from streamlit_folium import st_folium
from src.report_generator import ReportGenerator


# ============================
# PAGE CONFIG
# ============================
st.set_page_config(
    page_title="IoT Vehicle Tracking System",
    layout="wide"
)

st.title("🚗 IoT Vehicle Tracking & Theft Prevention System")


# ============================
# FILE PATHS
# ============================
VEHICLE_FILE = "data/vehicle_history.csv"
ALERT_FILE = "data/alerts.csv"

if not os.path.exists(VEHICLE_FILE):
    st.error("vehicle_history.csv not found. Run tracker first.")
    st.stop()

df = pd.read_csv(VEHICLE_FILE)

# Fix timestamp
if "timestamp" in df.columns:
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")


# ============================
# SIDEBAR
# ============================
menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Live Map", "Analytics", "Alerts", "Reports"]
)

vehicles = df["vehicle_id"].unique()
selected_vehicle = st.sidebar.selectbox("Select Vehicle", vehicles)

df_filtered = df[df["vehicle_id"] == selected_vehicle]


# ============================
# DASHBOARD
# ============================
if menu == "Dashboard":

    st.header("📊 Fleet Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Vehicles", df["vehicle_id"].nunique())
    col2.metric("Total Records", len(df))
    col3.metric("Avg Speed", round(df["speed"].mean(), 2))
    col4.metric("Max Risk", df["risk_score"].max())

    st.divider()

    st.subheader(f"📌 Latest Data - {selected_vehicle}")

    st.dataframe(df_filtered.tail(10))


# ============================
# LIVE MAP
# ============================
elif menu == "Live Map":

    st.header("🗺 Live Vehicle Tracking")

    # ONLY selected vehicle (FIXED)
    latest = df_filtered.tail(1)

    if not latest.empty:

        center_lat = latest["latitude"].mean()
        center_lon = latest["longitude"].mean()

        m = folium.Map(location=[center_lat, center_lon], zoom_start=12)

        for _, row in latest.iterrows():

            color = (
                "green" if row["risk_score"] < 50 else
                "orange" if row["risk_score"] < 80 else
                "red"
            )

            folium.Marker(
                [row["latitude"], row["longitude"]],
                popup=f"""
                Vehicle: {row['vehicle_id']}<br>
                Status: {row['status']}<br>
                Risk: {row['risk_score']}
                """,
                icon=folium.Icon(color=color)
            ).add_to(m)

        st_folium(m, width=1200, height=600)

    else:
        st.warning("No data available for selected vehicle")


# ============================
# ANALYTICS
# ============================
elif menu == "Analytics":

    st.header(f"📈 Analytics - {selected_vehicle}")

    fig1 = px.line(
        df_filtered,
        x="timestamp",
        y="speed",
        title="Speed Trend"
    )
    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.line(
        df_filtered,
        x="timestamp",
        y="risk_score",
        title="Risk Score Trend"
    )
    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Vehicle Summary")

    summary = df.groupby("vehicle_id").agg({
        "speed": "mean",
        "risk_score": "max",
        "fuel": "mean",
        "battery": "mean"
    }).reset_index()

    st.dataframe(summary)


# ============================
# ALERTS
# ============================
elif menu == "Alerts":

    st.header("🚨 Alert Center")

    if os.path.exists(ALERT_FILE):

        alerts = pd.read_csv(ALERT_FILE)

        # FIXED FILTER
        alerts = alerts[
            alerts["vehicle_id"] == selected_vehicle
        ]

        if len(alerts) > 0:
            st.dataframe(alerts)
        else:
            st.info("No alerts for selected vehicle")

    else:
        st.success("No alerts found")


# ============================
# REPORTS
# ============================
elif menu == "Reports":

    st.header("📄 Reports")

    if st.button("Generate PDF Report"):

        generator = ReportGenerator()
        generator.generate_pdf(
            VEHICLE_FILE,
            "reports/vehicle_report.pdf"
        )

        st.success("Report Generated Successfully")

    report_path = "reports/vehicle_report.pdf"

    if os.path.exists(report_path):

        with open(report_path, "rb") as file:

            st.download_button(
                "Download PDF Report",
                file,
                file_name="vehicle_report.pdf"
            )

    csv = df.to_csv(index=False)

    st.download_button(
        "Download CSV Data",
        csv,
        file_name="vehicle_history.csv"
    )
    # ..