"""
Simulate real-time IoT sensor data streams
"""

import time
import json
import random
from datetime import datetime
from pathlib import Path

LOG_DIR = Path("../edge-layer/data_acquisition/logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

BATCH_ID = "CITRUS-BATCH-001"
SENSOR_ID = "FLOW-METER-01"

def generate_sensor_data():
    return {
        "sensor_id": SENSOR_ID,
        "batch_id": BATCH_ID,
        "timestamp": datetime.utcnow().isoformat(),
        "water_flow_l_min": round(random.uniform(8.0, 15.0), 2),
        "energy_kwh": round(random.uniform(0.2, 0.6), 3)
    }

def main():
    print("Starting sensor stream simulation...")
    for i in range(30):
        data = generate_sensor_data()

        log_file = LOG_DIR / f"{BATCH_ID}.log"
        with open(log_file, "a") as f:
            f.write(json.dumps(data) + "\n")

        print(f"[{data['timestamp']}] Data logged:", data)
        time.sleep(5)

    print("Simulation completed.")

if __name__ == "__main__":
    main()
