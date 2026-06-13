from datetime import datetime


class AlertManager:

    def create_alert(
        self,
        vehicle_id,
        status
    ):

        return {
            "timestamp": datetime.now(),
            "vehicle_id": vehicle_id,
            "alert": status
        }
        # ..