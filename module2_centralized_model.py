# ================================
# Module 2: Centralized Model Training
# ================================

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

print("🔹 Loading datasets...")

# Load user datasets created in Module 1
typical = pd.read_csv("typical.csv")
athletic = pd.read_csv("athletic.csv")
diver = pd.read_csv("diver.csv")

# Merge all datasets (centralized learning)
data = pd.concat([typical, athletic, diver])

print("🔹 Dataset loaded successfully")
print("Total samples:", data.shape[0])

# Split features and target
X = data.drop(["target", "user_type"], axis=1)
y = data["target"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("🔹 Training centralized model...")

# Train Logistic Regression model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Evaluate model
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("✅ Module 2 Completed Successfully")
print("📊 Centralized Model Accuracy:", round(accuracy, 4))
