import math
from src.config import SAFE_ZONE_CENTER
from src.config import SAFE_RADIUS_KM


def calculate_distance(lat1, lon1, lat2, lon2):

    radius = 6371

    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)

    a = (
        math.sin(d_lat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(d_lon / 2) ** 2
    )

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

    return radius * c


def is_inside_geofence(lat, lon):

    distance = calculate_distance(
        lat,
        lon,
        SAFE_ZONE_CENTER["lat"],
        SAFE_ZONE_CENTER["lon"]
    )

    return distance <= SAFE_RADIUS_KM
# ..