from datetime import datetime

from src.simulator import VehicleSimulator
from src.geofence import is_inside_geofence
from src.theft_engine import TheftEngine
from src.health_monitor import VehicleHealth
from src.alerts import AlertManager

from src.data_logger import append_record

from src.config import (
    VEHICLE_IDS,
    VEHICLE_LOG_FILE,
    ALERT_LOG_FILE
)


class VehicleTracker:

    def __init__(self):

        self.simulator = VehicleSimulator()

        self.theft_engine = TheftEngine()

        self.health = VehicleHealth()

        self.alert_manager = AlertManager()

    def run_cycle(self):

        for vehicle_id in VEHICLE_IDS:

            lat, lon = (
                self.simulator
                .get_next_location()
            )

            speed = (
                self.simulator
                .get_speed()
            )

            fuel = (
                self.simulator
                .get_fuel()
            )

            battery = (
                self.simulator
                .get_battery()
            )

            temp = (
                self.simulator
                .get_engine_temp()
            )

            inside = (
                is_inside_geofence(
                    lat,
                    lon
                )
            )

            risk = (
                self.theft_engine
                .calculate_risk(
                    speed,
                    inside
                )
            )

            status = (
                self.theft_engine
                .get_status(risk)
            )

            health_status = (
                self.health.analyze(
                    fuel,
                    battery,
                    temp
                )
            )

            maps_url = (
                f"https://maps.google.com/?q="
                f"{lat},{lon}"
            )

            record = {

                "timestamp":
                    datetime.now(),

                "vehicle_id":
                    vehicle_id,

                "latitude":
                    lat,

                "longitude":
                    lon,

                "speed":
                    speed,

                "fuel":
                    fuel,

                "battery":
                    battery,

                "temperature":
                    temp,

                "health":
                    health_status,

                "risk_score":
                    risk,

                "status":
                    status,

                "maps_url":
                    maps_url
            }

            append_record(
                VEHICLE_LOG_FILE,
                record
            )

            if status != "SAFE":

                alert = (
                    self.alert_manager
                    .create_alert(
                        vehicle_id,
                        status
                    )
                )

                append_record(
                    ALERT_LOG_FILE,
                    alert
                )
                # ..