from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

model = joblib.load("model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    hours = float(request.form["hours"])
    sleep = float(request.form["sleep"])
    attendance = float(request.form["attendance"])

    prediction = model.predict([[hours, sleep, attendance]])

    return render_template("index.html", prediction=prediction[0])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)