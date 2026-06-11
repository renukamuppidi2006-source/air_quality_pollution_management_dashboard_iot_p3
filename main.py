import random
import requests
import pandas as pd
import time
from datetime import datetime
import os
from sklearn.linear_model import LinearRegression
import numpy as np

WRITE_API_KEY = "MLKLIMXGWCDRV0NZ"

csv_file = "air_quality_log.csv"

if not os.path.exists(csv_file):
    pd.DataFrame(columns=[
        "Timestamp",
        "AQI",
        "Temperature",
        "Humidity",
        "Gas",
        "Status"
    ]).to_csv(csv_file, index=False)

print("Air Quality Monitoring Started...")

while True:

    aqi = random.randint(20, 300)
    temperature = random.randint(22, 40)
    humidity = random.randint(35, 90)
    gas = random.randint(100, 1000)

    if aqi <= 50:
        status = "Good"
    elif aqi <= 100:
        status = "Moderate"
    elif aqi <= 200:
        status = "Poor"
    else:
        status = "Hazardous"

    timestamp = datetime.now()

    new_data = pd.DataFrame([{
        "Timestamp": timestamp,
        "AQI": aqi,
        "Temperature": temperature,
        "Humidity": humidity,
        "Gas": gas,
        "Status": status
    }])

    new_data.to_csv(
        csv_file,
        mode="a",
        header=False,
        index=False
    )

    url = "https://api.thingspeak.com/update"

    payload = {
        "api_key": WRITE_API_KEY,
        "field1": aqi,
        "field2": temperature,
        "field3": humidity,
        "field4": gas
    }

    try:
        requests.get(url, params=payload)
    except:
        pass

    print(
        f"{timestamp} | AQI:{aqi} | Temp:{temperature}°C | "
        f"Humidity:{humidity}% | Gas:{gas} | {status}"
    )

    time.sleep(20)