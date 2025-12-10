# test_model.py
import joblib
import numpy as np

# Load the saved model
model = joblib.load("model.pkl")

# Example input data [Sleep_Hours, Water_Intake, Diet_Quality, Pollution_Level, Temperature, Humidity]
sample_data = np.array([
    [8, 2.5, 4, 2, 26, 55],  # well-balanced lifestyle
    [5, 1, 2, 4, 33, 40],    # poor sleep/water, high pollution
    [7, 1.8, 3, 5, 30, 70]   # moderate conditions
])

# Make predictions
predictions = model.predict(sample_data)

# Print results
for i, pred in enumerate(predictions):
    print(f"Sample {i+1} → Predicted Skin Condition: {pred}")
