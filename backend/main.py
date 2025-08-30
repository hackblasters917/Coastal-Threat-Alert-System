from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random
from datetime import datetime

app = FastAPI()

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Predefined coastal locations (lat, lon)
locations = [
    {"name": "Mumbai", "lat": 19.076, "lon": 72.8777},
    {"name": "Chennai", "lat": 13.0827, "lon": 80.2707},
    {"name": "Kochi", "lat": 9.9312, "lon": 76.2673},
    {"name": "Kolkata", "lat": 22.5726, "lon": 88.3639},
    {"name": "Visakhapatnam", "lat": 17.6868, "lon": 83.2185},
]

# Function to assign severity
def classify_anomaly(value):
    if value < 0.4:
        return "Watch"
    elif value < 0.7:
        return "Warning"
    else:
        return "Emergency"

@app.get("/anomalies")
def get_anomalies():
    anomalies = []
    for loc in locations:
        value = random.random()
        severity = classify_anomaly(value)
        anomalies.append({
            "location": loc["name"],
            "lat": loc["lat"],
            "lon": loc["lon"],
            "value": value,
            "severity": severity,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        })
    return anomalies
