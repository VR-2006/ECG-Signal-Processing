import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def process_ecg(file):
    data = pd.read_csv(file)

    time = data["Time"].values
    ecg = data["ECG"].values

    
    noise = np.random.normal(0, 0.2, len(ecg))
    noisy_ecg = ecg + noise

    
    filtered_ecg = np.convolve(noisy_ecg, np.ones(3)/3, mode='same')

    
    threshold = np.mean(filtered_ecg) + 0.3
    peaks = []

    for i in range(1, len(filtered_ecg)-1):
        if (
            filtered_ecg[i] > filtered_ecg[i-1] and
            filtered_ecg[i] > filtered_ecg[i+1] and
            filtered_ecg[i] > threshold
        ):
            peaks.append(i)

    
    peak_times = time[peaks]
    if len(peak_times) > 1:
        intervals = np.diff(peak_times)
        heart_rate = 60 / np.mean(intervals)
    else:
        heart_rate = 0

    
    plt.figure(figsize=(10,5))
    plt.plot(time, filtered_ecg, label="Filtered ECG")
    plt.scatter(time[peaks], filtered_ecg[peaks], color='red', label="Peaks")
    plt.title(f"ECG Analysis (HR: {round(heart_rate,2)} BPM)")
    plt.xlabel("Time")
    plt.ylabel("Amplitude")
    plt.legend()
    plt.grid()

    
    plt.savefig("ecg_output.png")
    plt.show()

    print("Detected Peaks:", len(peaks))
    print("Heart Rate:", round(heart_rate,2), "BPM")


process_ecg("ecg_data.csv")