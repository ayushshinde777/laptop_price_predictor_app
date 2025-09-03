from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

with open("laptop_model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/predict", methods=["POST"])
def predict():
    if request.method == "POST":

        ram = int(request.form["ram"])
        display = int(request.form["display"])
        processor = int(request.form["processor"])
        ssd = int(request.form["ssd"])
        brand = int(request.form["brand"])
        gpu = int(request.form["gpu"])

        d1 = [8] if ram == 1 else [12] if ram == 2 else [16]

        d2 = [14] if display == 1 else [15.6]

        if processor == 1:
            d3 = [1, 0, 0, 0]
        elif processor == 2:
            d3 = [0, 1, 0, 0]
        elif processor == 3:
            d3 = [0, 0, 1, 0]
        else:
            d3 = [0, 0, 0, 1]

        d4 = [1, 0] if ssd == 1 else [0, 1]

        if brand == 1:
            d5 = [1, 0, 0, 0, 0]
        elif brand == 2:
            d5 = [0, 1, 0, 0, 0]
        elif brand == 3:
            d5 = [0, 0, 1, 0, 0]
        elif brand == 4:
            d5 = [0, 0, 0, 1, 0]
        else:
            d5 = [0, 0, 0, 0, 1]

        if gpu == 1:
            d6 = [1, 0, 0]
        elif gpu == 2:
            d6 = [0, 1, 0]
        else:
            d6 = [0, 0, 1]

        final_features = d1 + d2 + d3 + d4 + d5 + d6

        prediction = model.predict([final_features])[0]

        return render_template("home.html", prediction_text=f"Predicted Laptop Price: ₹ {round(prediction, 2)}")

if __name__ == "__main__":
    app.run(debug=True)
