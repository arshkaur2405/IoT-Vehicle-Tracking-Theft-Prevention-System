import os
import time

from src.tracker import VehicleTracker


os.makedirs(
    "data",
    exist_ok=True
)

os.makedirs(
    "reports",
    exist_ok=True
)

tracker = VehicleTracker()

print(
    "\nVehicle Tracking Started...\n"
)

for i in range(50):

    tracker.run_cycle()

    print(
        f"Cycle {i+1} completed"
    )

    time.sleep(1)

print(
    "\nSimulation Finished\n"
)
# ...