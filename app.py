
from flask import Flask, request, jsonify
from database import init_db, save_aqi_data, fetch_city_data
from model import train_model, predict_aqi
from utils import fetch_api_data
import openai

app = Flask(__name__)

# OpenAI API Key
openai.api_key = "YOUR_OPENAI_KEY"

# Initialize DB
init_db()

@app.route("/")
def home():
    return {"msg": "Air Quality Monitoring System Running"}

# Fetch & Store AQI Data
@app.route("/update_data/<city>", methods=["GET"])
def update_data(city):
    data = fetch_api_data(city)
    save_aqi_data(city, data)
    return {"msg": f"Data updated for {city}"}

# AQI Prediction
@app.route("/predict/<city>", methods=["GET"])
def predict(city):
    city_data = fetch_city_data(city)
    prediction = predict_aqi(city_data)
    return {"city": city, "predicted_aqi": prediction}

# Health Advice (GenAI)
@app.route("/advice/<city>", methods=["GET"])
def advice(city):
    city_data = fetch_city_data(city)
    latest_aqi = city_data[-1]["aqi"]

    prompt = f"Provide health advice for a city with AQI {latest_aqi}."
    response = openai.Completion.create(
        model="text-davinci-003",
        prompt=prompt,
        max_tokens=150
    )
    advice_text = response.choices[0].text.strip()

    return {"city": city, "aqi": latest_aqi, "advice": advice_text}

if __name__ == "__main__":
    app.run(debug=True)
