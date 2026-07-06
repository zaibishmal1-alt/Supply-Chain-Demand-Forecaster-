import joblib

# Load the trained model
model = joblib.load("demand_model.pkl")

# Ask the user to enter sales
sales = float(input("Enter Sales: "))

# Predict demand
prediction = model.predict([[sales]])

# Display the result
print("Predicted Demand:", prediction[0])