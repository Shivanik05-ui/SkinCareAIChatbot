# train_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Step 1: Load dataset
df = pd.read_csv("dataset.csv")

# Step 2: Split features and labels
X = df[['Sleep_Hours', 'Water_Intake', 'Diet_Quality', 'Pollution_Level', 'Temperature', 'Humidity']]
y = df['Skin_Condition']

# Step 3: Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 4: Train the Decision Tree model
model = DecisionTreeClassifier(max_depth=5, random_state=42)
model.fit(X_train, y_train)

# Step 5: Evaluate the model
y_pred = model.predict(X_test)
print("✅ Model trained successfully!")
print("\n🎯 Accuracy:", accuracy_score(y_test, y_pred))
print("\n📊 Classification Report:\n", classification_report(y_test, y_pred))

# Step 6: Display the decision tree rules (for your report/viva)
rules = export_text(model, feature_names=list(X.columns))
print("\n🌳 Decision Tree Rules:\n", rules)

# Step 7: Save the model for later use
joblib.dump(model, "model.pkl")
print("\n💾 Model saved as model.pkl successfully!")
