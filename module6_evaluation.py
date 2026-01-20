# ================================
# Module 6: Evaluation & Visualization
# ================================

import matplotlib.pyplot as plt

print("🔹 Module 6 Started: Evaluation")

# Simulated accuracy values
accuracy_before = [0.70, 0.71, 0.72, 0.73]
accuracy_after = [0.70, 0.76, 0.82, 0.87]

print("Accuracy before adaptation:", accuracy_before)
print("Accuracy after adaptation:", accuracy_after)

# Plot performance
plt.figure()
plt.plot(accuracy_before, label="Before Adaptation")
plt.plot(accuracy_after, label="After Adaptation")
plt.xlabel("Time")
plt.ylabel("Accuracy")
plt.title("Federated HeartCare Performance")
plt.legend()
plt.show()

print("✅ Module 6 Completed Successfully")
