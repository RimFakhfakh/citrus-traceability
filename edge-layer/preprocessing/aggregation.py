# aggregation.py
import numpy as np

def aggregate_average(data):
    """
    Compute the average of a list of sensor readings.
    """
    return np.mean(data)

def aggregate_sum(data):
    """
    Compute the sum of a list of sensor readings.
    """
    return np.sum(data)

def aggregate_max(data):
    """
    Compute the maximum value of a list of sensor readings.
    """
    return np.max(data)

# Example usage
if __name__ == "__main__":
    sample_data = [10, 12, 11, 13, 12, 11]
    print("Average:", aggregate_average(sample_data))
    print("Sum:", aggregate_sum(sample_data))
    print("Max:", aggregate_max(sample_data))
