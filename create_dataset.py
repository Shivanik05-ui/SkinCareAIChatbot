# create_dataset.py
import pandas as pd
import numpy as np
import random

# Set random seeds for reproducibility
random.seed(42)
np.random.seed(42)

# Number of data samples
N = 300

# Generate synthetic input features
sleep_hours = np.round(np.random.normal(7, 1.5, N), 1)      # average 7 hours
water_intake = np.round(np.random.normal(2.0, 0.7, N), 2)   # liters per day
diet_quality = np.clip(np.random.randint(1, 6, N), 1, 5)    # 1–5 scale
pollution = np.clip(np.random.randint(1, 6, N), 1, 5)       # 1–5 scale
temperature = np.round(np.random.normal(27, 6, N), 1)       # °C
humidity = np.clip(np.round(np.random.normal(55, 18, N), 1), 10, 100)  # %

# Function to label each row
def label_row(sleep, water, diet, poll, temp, humid):
    dehydration = (2.5 - water) + max(0, (6.5 - sleep)/2)
    stress = (poll / 5) + (3 - diet) / 2

    if humid < 35 and dehydration > 1.2:
        return 'Dry'
    elif dehydration > 0.8 and stress > 0.6:
        return 'Dull'
    elif stress > 0.8 or humid > 70:
        return 'Oily'
    elif sleep >= 7 and water >= 2 and diet >= 3 and poll <= 3:
        return 'Healthy'
    else:
        return random.choice(['Dull', 'Oily', 'Dry'])

# Create the labels
labels = [label_row(sleep_hours[i], water_intake[i], diet_quality[i],
                    pollution[i], temperature[i], humidity[i]) for i in range(N)]

# Create the DataFrame
df = pd.DataFrame({
    'Sleep_Hours': sleep_hours,
    'Water_Intake': water_intake,
    'Diet_Quality': diet_quality,
    'Pollution_Level': pollution,
    'Temperature': temperature,
    'Humidity': humidity,
    'Skin_Condition': labels
})

# Save to CSV
df.to_csv("dataset.csv", index=False)
print("✅ Synthetic dataset created successfully and saved as dataset.csv")
print(df.head(10))
