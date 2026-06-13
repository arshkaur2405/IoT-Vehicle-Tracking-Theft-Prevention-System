"""
Project Configuration - IoT Vehicle Tracking System (Upgraded)
"""

# ==================================
# VEHICLE SETTINGS
# ==================================

VEHICLE_IDS = [
    "VH001",
    "VH002",
    "VH003",
    "VH004",
    "VH005"
]

VEHICLE_TYPES = {

    "VH001": "School Bus",
    "VH002": "Delivery Van",
    "VH003": "Taxi",
    "VH004": "Truck",
    "VH005": "Emergency Vehicle"
}

# ==================================
# GEOFENCE
# ==================================

SAFE_ZONE_CENTER = {
    "lat": 30.7046,
    "lon": 76.7179
}

SAFE_RADIUS_KM = 2

# ==================================
# THEFT ENGINE
# ==================================

HIGH_RISK_SCORE = 80
MEDIUM_RISK_SCORE = 50

# Theft probability in simulation
THEFT_PROBABILITY = 0.05

# ==================================
# VEHICLE HEALTH
# ==================================

MIN_FUEL = 15
MIN_BATTERY = 20

# ==================================
# FILES
# ==================================

VEHICLE_LOG_FILE = "data/vehicle_history.csv"
ALERT_LOG_FILE = "data/alerts.csv"

REPORT_FOLDER = "reports"

# ==================================
# DASHBOARD
# ==================================

MAP_ZOOM = 13

# ==================================
# SIMULATION
# ==================================

SIMULATION_INTERVAL = 2

MAX_SPEED = 100
MIN_SPEED = 0
# ..