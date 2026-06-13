import random
from datetime import datetime


class VehicleSimulator:

    def __init__(self):

        # ============================
        # VEHICLE ROUTES (REALISTIC)
        # ============================
        self.vehicle_routes = {

            "VH001": [
                (30.7046, 76.7179),
                (30.7060, 76.7200),
                (30.7080, 76.7230),
                (30.7100, 76.7260),
                (30.7120, 76.7290)
            ],

            "VH002": [
                (30.7150, 76.7300),
                (30.7170, 76.7320),
                (30.7190, 76.7340),
                (30.7210, 76.7360),
                (30.7230, 76.7380)
            ],

            "VH003": [
                (30.7000, 76.7100),
                (30.7020, 76.7120),
                (30.7040, 76.7140),
                (30.7060, 76.7160),
                (30.7080, 76.7180)
            ],

            "VH004": [
                (30.7250, 76.7450),
                (30.7270, 76.7470),
                (30.7290, 76.7490),
                (30.7310, 76.7510),
                (30.7330, 76.7530)
            ],

            "VH005": [
                (30.7350, 76.7600),
                (30.7370, 76.7620),
                (30.7390, 76.7640),
                (30.7410, 76.7660),
                (30.7430, 76.7680)
            ]
        }

        # Route index per vehicle
        self.indices = {
            vid: 0 for vid in self.vehicle_routes
        }

        # ============================
        # VEHICLE STATE (REALISTIC)
        # ============================
        self.fuel = {vid: random.randint(60, 100) for vid in self.vehicle_routes}
        self.battery = {vid: random.randint(70, 100) for vid in self.vehicle_routes}
        self.engine_temp = {vid: random.randint(70, 85) for vid in self.vehicle_routes}

    # =================================================
    # GPS LOCATION (ROUTE-BASED + NOISE)
    # =================================================
    def get_next_location(self, vehicle_id):

        route = self.vehicle_routes[vehicle_id]
        index = self.indices[vehicle_id]

        lat, lon = route[index]

        # simulate GPS noise (real world behavior)
        lat += random.uniform(-0.00025, 0.00025)
        lon += random.uniform(-0.00025, 0.00025)

        # move to next point
        index += 1
        if index >= len(route):
            index = 0

        self.indices[vehicle_id] = index

        return round(lat, 6), round(lon, 6)

    # =================================================
    # SPEED (dynamic behavior)
    # =================================================
    def get_speed(self, vehicle_id=None):

        base = random.randint(25, 85)

        # occasional speed burst
        if random.random() < 0.1:
            base += random.randint(10, 20)

        return min(base, 120)

    # =================================================
    # FUEL (gradual decay)
    # =================================================
    def get_fuel(self, vehicle_id):

        self.fuel[vehicle_id] -= random.uniform(0.2, 1.2)

        if self.fuel[vehicle_id] < 5:
            self.fuel[vehicle_id] = random.randint(60, 100)

        return round(self.fuel[vehicle_id], 2)

    # =================================================
    # BATTERY (slow decay)
    # =================================================
    def get_battery(self, vehicle_id):

        self.battery[vehicle_id] -= random.uniform(0.1, 0.5)

        if self.battery[vehicle_id] < 10:
            self.battery[vehicle_id] = random.randint(70, 100)

        return round(self.battery[vehicle_id], 2)

    # =================================================
    # ENGINE TEMPERATURE (depends on usage)
    # =================================================
    def get_engine_temp(self, vehicle_id):

        speed_factor = random.randint(0, 10)

        self.engine_temp[vehicle_id] += random.uniform(-0.5, 1.5)

        temp = self.engine_temp[vehicle_id] + speed_factor

        # cooling effect
        if temp > 95:
            temp -= random.uniform(2, 5)

        return round(temp, 2)
    # ..