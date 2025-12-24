# anomaly_flags.py
def flag_threshold_exceedance(data, upper_threshold=None, lower_threshold=None):
    """
    Flag sensor readings exceeding defined thresholds.
    
    Parameters:
        data (list or array): Sensor readings
        upper_threshold (float): Maximum allowed value
        lower_threshold (float): Minimum allowed value
    
    Returns:
        list of bool: True if reading is anomalous, False otherwise
    """
    flags = []
    for value in data:
        if (upper_threshold is not None and value > upper_threshold) or \
           (lower_threshold is not None and value < lower_threshold):
            flags.append(True)
        else:
            flags.append(False)
    return flags

def flag_sudden_change(data, max_delta):
    """
    Flag sudden changes between consecutive readings.
    
    Parameters:
        data (list or array): Sensor readings
        max_delta (float): Maximum allowed difference between consecutive readings
    
    Returns:
        list of bool: True if sudden change detected
    """
    flags = [False]  # first point cannot be checked
    for i in range(1, len(data)):
        flags.append(abs(data[i] - data[i-1]) > max_delta)
    return flags

# Example usage
if __name__ == "__main__":
    sample_data = [10, 12, 11, 25, 13, 12, 11]
    print("Threshold flags (>20):", flag_threshold_exceedance(sample_data, upper_threshold=20))
    print("Sudden change flags (>5):", flag_sudden_change(sample_data, max_delta=5))
