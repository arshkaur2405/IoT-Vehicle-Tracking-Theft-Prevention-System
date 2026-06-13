from datetime import datetime


class TheftEngine:

    def calculate_risk(
        self,
        speed,
        geofence_status
    ):

        risk = 0

        if speed > 80:
            risk += 30

        if not geofence_status:
            risk += 50

        current_hour = datetime.now().hour

        if current_hour >= 22 or current_hour <= 5:
            risk += 20

        return min(risk, 100)

    def get_status(self, risk):

        if risk >= 80:
            return "THEFT ALERT"

        if risk >= 50:
            return "WARNING"

        return "SAFE"
    # ..