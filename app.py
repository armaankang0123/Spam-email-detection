
from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    msg = request.form["message"]

    msg_vec = vectorizer.transform([msg.lower()])
    prediction = model.predict(msg_vec)

    result = "Spam" if prediction[0] == 1 else "Ham"

    return render_template("index.html", prediction=result)

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)