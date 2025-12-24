# filtering.py
import numpy as np

def moving_average_filter(data, window_size=3):
    """
    Apply a simple moving average filter to smooth sensor data.
    
    Parameters:
        data (list or np.array): List of numeric sensor readings
        window_size (int): Number of consecutive points to average
        
    Returns:
        np.array: Filtered data
    """
    if len(data) < window_size:
        return np.array(data)
    return np.convolve(data, np.ones(window_size)/window_size, mode='valid')

def remove_outliers(data, threshold=3.0):
    """
    Remove outliers from sensor data using z-score.
    
    Parameters:
        data (list or np.array): Sensor readings
        threshold (float): Z-score above which a point is considered outlier
    
    Returns:
        np.array: Cleaned data
    """
    data = np.array(data)
    mean = np.mean(data)
    std = np.std(data)
    z_scores = np.abs((data - mean) / std)
    return data[z_scores < threshold]

# Example usage
if __name__ == "__main__":
    sample_data = [10, 12, 11, 100, 13, 12, 11]
    cleaned = remove_outliers(sample_data)
    smoothed = moving_average_filter(cleaned, window_size=3)
    print("Original:", sample_data)
    print("Cleaned:", cleaned)
    print("Smoothed:", smoothed)
