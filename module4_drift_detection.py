# ================================
# Module 4: Concept Drift Detection (Pure Python)
# ================================

import numpy as np

print("🔹 Module 4 Started: Concept Drift Detection")

# Simulated heart rate data stream
data = np.random.normal(70, 3, 100)

# Introduce drift after index 50
data[50:] += 20

window_size = 10
threshold = 8

for i in range(window_size, len(data)):
    prev_window = data[i-window_size:i]
    curr_window = data[i:i+window_size]

    if len(curr_window) < window_size:
        break

    prev_mean = np.mean(prev_window)
    curr_mean = np.mean(curr_window)

    if abs(curr_mean - prev_mean) > threshold:
        print(f"⚠ Concept Drift Detected at index {i}")
        break

print("✅ Module 4 Completed Successfully")
