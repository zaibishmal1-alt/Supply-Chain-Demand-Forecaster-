import sys
import joblib
import pandas as pd
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox
)
from PyQt5.QtGui import QFont

# Load trained model
model = joblib.load("demand_model.pkl")

# Create application
app = QApplication(sys.argv)

# Create main window
window = QWidget()
window.setWindowTitle("Supply Chain Demand Forecaster")
window.setGeometry(300, 200, 550, 350)

# Window background color
window.setStyleSheet("background-color: #f4f6f7;")

# Title
title = QLabel("Supply Chain Demand Forecaster", window)
title.setFont(QFont("Arial", 18, QFont.Bold))
title.move(70, 20)

# Subtitle
subtitle = QLabel("Predict Material Demand for Inventory Optimization", window)
subtitle.setFont(QFont("Arial", 10))
subtitle.move(70, 55)

# Sales label
sales_label = QLabel("Enter Sales:", window)
sales_label.setFont(QFont("Arial", 11))
sales_label.move(70, 120)

# Sales input
sales_input = QLineEdit(window)
sales_input.setPlaceholderText("Example: 250")
sales_input.setFont(QFont("Arial", 11))
sales_input.move(200, 115)
sales_input.resize(180, 35)

# Result label
result_label = QLabel("", window)
result_label.setFont(QFont("Arial", 12))
result_label.move(70, 250)
result_label.resize(400, 40)

# Predict function
def predict():
    try:
        sales = float(sales_input.text())

        input_data = pd.DataFrame({"Sales": [sales]})
        prediction = model.predict(input_data)

        result_label.setText(
            f"Predicted Demand: {prediction[0]:.2f} units"
        )

    except ValueError:
        QMessageBox.warning(
            window,
            "Invalid Input",
            "Please enter a valid numeric sales value."
        )

# Predict button
button = QPushButton("Predict Demand", window)
button.setFont(QFont("Arial", 11))
button.move(200, 180)
button.resize(180, 40)

button.setStyleSheet("""
QPushButton{
    background-color:#2E86C1;
    color:white;
    border-radius:8px;
}
QPushButton:hover{
    background-color:#1B4F72;
}
""")

button.clicked.connect(predict)

# Show window
window.show()

# Run application
sys.exit(app.exec())