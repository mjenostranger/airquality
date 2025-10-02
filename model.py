
import numpy as np
import tensorflow as tf
from tensorflow.keras import Sequential
from tensorflow.keras.layers import LSTM, Dense

# Train simple LSTM for AQI prediction
def train_model(data):
    X = np.array([d["aqi"] for d in data[:-1]])
    y = np.array([d["aqi"] for d in data[1:]])

    X = X.reshape((X.shape[0], 1, 1))

    model = Sequential([
        LSTM(50, activation="relu", input_shape=(1,1)),
        Dense(1)
    ])
    model.compile(optimizer="adam", loss="mse")
    model.fit(X, y, epochs=10, verbose=0)
    return model

# Predict next-day AQI
def predict_aqi(data):
    model = train_model(data)
    last_value = np.array([[data[-1]["aqi"]]]).reshape((1,1,1))
    prediction = model.predict(last_value, verbose=0)
    return int(prediction[0][0])
