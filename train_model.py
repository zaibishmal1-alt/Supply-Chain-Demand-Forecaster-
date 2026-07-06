import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Load the dataset
data = pd.read_csv("demand_data.csv")

# Input (Sales)
X = data[["Sales"]]

# Output (Demand)
y = data["Demand"]

# Train the model
model = LinearRegression()
model.fit(X, y)

# Save the trained model
joblib.dump(model, "demand_model.pkl")

print("Model trained successfully!")