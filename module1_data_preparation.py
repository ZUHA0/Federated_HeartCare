# ================================
# Module 1: Data Preparation & User Simulation
# ================================

import pandas as pd
import numpy as np

# Column names for UCI Heart Disease dataset
columns = [
    "age", "sex", "cp", "trestbps", "chol",
    "fbs", "restecg", "thalach", "exang",
    "oldpeak", "slope", "ca", "thal", "target"
]

# Load dataset (converted from processed.cleveland.data)
data = pd.read_csv("heart.csv", header=None, names=columns)

# Handle missing values
data.replace("?", pd.NA, inplace=True)
data.dropna(inplace=True)
data = data.astype(float)

# Convert target to binary classification
data["target"] = data["target"].apply(lambda x: 1 if x > 0 else 0)

# --------------------------------
# Simulate User Categories
# --------------------------------
def simulate_users(df):
    typical = df.copy()
    athletic = df.copy()
    diver = df.copy()

    # Typical users – baseline
    typical["user_type"] = "Typical"

    # Athletic users – lower resting heart rate
    athletic["thalach"] -= np.random.randint(5, 15, size=len(athletic))
    athletic["user_type"] = "Athletic"

    # Divers – larger heart variations
    diver["thalach"] -= np.random.randint(10, 20, size=len(diver))
    diver["user_type"] = "Diver"

    return typical, athletic, diver

# Generate datasets
typical, athletic, diver = simulate_users(data)

# Save datasets
typical.to_csv("typical.csv", index=False)
athletic.to_csv("athletic.csv", index=False)
diver.to_csv("diver.csv", index=False)

print("✔ Module 1 Completed: User datasets created")