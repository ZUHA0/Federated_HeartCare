# ================================
# Module 3: Federated Learning Simulation
# ================================

import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression

print("🔹 Module 3 Started: Federated Learning")

# Load client datasets
clients = {
    "Typical": pd.read_csv("typical.csv"),
    "Athletic": pd.read_csv("athletic.csv"),
    "Diver": pd.read_csv("diver.csv")
}

def train_local_model(client_name, data):
    X = data.drop(["target", "user_type"], axis=1)
    y = data["target"]

    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)

    print(f"✔ Client {client_name} trained locally")
    return model.coef_, model.intercept_

# Federated Averaging
rounds = 3
global_weights = None
global_bias = None

for r in range(rounds):
    print(f"\n🔄 Federated Round {r + 1}")
    weights = []
    biases = []

    for client_name, data in clients.items():
        w, b = train_local_model(client_name, data)
        weights.append(w)
        biases.append(b)

    global_weights = np.mean(weights, axis=0)
    global_bias = np.mean(biases, axis=0)

    print("🌐 Global model updated")

print("\n✅ Module 3 Completed: Federated Learning Finished")
