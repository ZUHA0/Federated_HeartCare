# ================================
# Module 5: Drift-Aware Model Swapping
# ================================

print("🔹 Module 5 Started: Model Swapping")

# Available models (simulated)
models = {
    "Typical": "Heart Model - Typical",
    "Athletic": "Heart Model - Athletic",
    "Diver": "Heart Model - Diver"
}

current_model = "Typical"
print(f"Current active model: {current_model}")

def swap_model(new_model):
    global current_model
    if new_model in models:
        current_model = new_model
        print(f"🔁 Model swapped to: {current_model}")
    else:
        print("❌ Requested model not found")

# Simulate drift-triggered swap
swap_model("Athletic")

print("✅ Module 5 Completed Successfully")
