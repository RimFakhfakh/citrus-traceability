import time
from sensor_reader import SensorReader
from timestamping import add_timestamp
from data_buffering import buffer_data

SENSOR_ID = "EDGE-01"
BATCH_ID = "C2025-TUN-A01"
STAGE = "irrigation"

sensor = SensorReader()

while True:
    data = sensor.read_all()
    data["sensor_id"] = SENSOR_ID
    data["batch_id"] = BATCH_ID
    data["stage"] = STAGE

    data = add_timestamp(data)
    buffer_data(data)

    print("Buffered:", data)
    time.sleep(300)  # 5 minutes
