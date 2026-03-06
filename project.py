import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import joblib
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("student_data.csv")

# Features and target
X = data[["Hours","Sleep","Attendance"]]
y = data["Marks"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Save model
joblib.dump(model,"model.pkl")

# Predict
y_pred = model.predict(X_test)

# Show accuracy
print("Model Accuracy:", model.score(X_test,y_test))

# Graph
plt.scatter(y_test,y_pred)
plt.xlabel("Actual Marks")
plt.ylabel("Predicted Marks")
plt.title("Actual vs Predicted Marks")
plt.show()