import json
import os

BUFFER_FILE = "edge_buffer.jsonl"

def buffer_data(data: dict):
    """
    Appends sensor data to a local buffer (JSON Lines format).
    """
    with open(BUFFER_FILE, "a") as f:
        f.write(json.dumps(data) + "\n")


def read_buffer():
    """
    Reads all buffered records.
    """
    if not os.path.exists(BUFFER_FILE):
        return []

    with open(BUFFER_FILE, "r") as f:
        return [json.loads(line) for line in f]


def clear_buffer():
    """
    Clears local buffer after successful synchronization.
    """
    if os.path.exists(BUFFER_FILE):
        os.remove(BUFFER_FILE)


if __name__ == "__main__":
    sample = {
        "sensor_id": "FLOW-01",
        "batch_id": "C2025-TUN-A01",
        "water_liters": 1.5,
        "energy_kwh": 0.12,
        "co2_grams": 90,
        "timestamp": "2025-07-01T10:15:00Z"
    }

    buffer_data(sample)
    print("Buffered records:", read_buffer())
