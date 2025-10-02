
import psycopg2
from psycopg2.extras import RealDictCursor

DB_CONFIG = {
    "dbname": "airquality",
    "user": "postgres",
    "password": "yourpassword",
    "host": "localhost"
}

def init_db():
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS city_aqi (
        id SERIAL PRIMARY KEY,
        city VARCHAR(50),
        aqi INT,
        temp FLOAT,
        humidity FLOAT,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()

def save_aqi_data(city, data):
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO city_aqi (city, aqi, temp, humidity)
    VALUES (%s, %s, %s, %s)
    """, (city, data["aqi"], data["temp"], data["humidity"]))
    conn.commit()
    conn.close()

def fetch_city_data(city):
    conn = psycopg2.connect(**DB_CONFIG, cursor_factory=RealDictCursor)
    cur = conn.cursor()
    cur.execute("SELECT * FROM city_aqi WHERE city=%s ORDER BY timestamp DESC LIMIT 100", (city,))
    rows = cur.fetchall()
    conn.close()
    return rows
