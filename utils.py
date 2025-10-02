
import random

def fetch_api_data(city):
    # Later: integrate CPCB + IMD APIs
    return {
        "aqi": random.randint(50, 300),   # Fake data for now
        "temp": random.uniform(20, 35),
        "humidity": random.uniform(30, 80)
    }
