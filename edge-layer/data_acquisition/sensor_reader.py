import random
import time

class SensorReader:
    """
    Simulates IoT sensor readings for environmental monitoring.
    """

    def read_water_flow(self):
        # Liters per interval
        return round(random.uniform(0.5, 2.0), 2)

    def read_energy(self):
        # kWh per interval
        return round(random.uniform(0.05, 0.20), 3)

    def read_co2(self):
        # grams CO2 equivalent
        return round(random.uniform(50, 150), 1)

    def read_all(self):
        return {
            "water_liters": self.read_water_flow(),
            "energy_kwh": self.read_energy(),
            "co2_grams": self.read_co2()
        }


if __name__ == "__main__":
    sensor = SensorReader()

    while True:
        data = sensor.read_all()
        print("Sensor data:", data)
        time.sleep(5)  # sampling interval
