from datetime import datetime, timezone

def add_timestamp(data: dict) -> dict:
    """
    Adds an ISO 8601 UTC timestamp to sensor data.
    """
    data["timestamp"] = datetime.now(timezone.utc).isoformat()
    return data


if __name__ == "__main__":
    sample = {"water_liters": 1.2}
    stamped = add_timestamp(sample)
    print(stamped)
