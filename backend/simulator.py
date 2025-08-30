# backend/simulator.py
"""
Simple multi-sensor simulator that posts readings to the backend.
Run: python simulator.py
"""

import requests, time, random, math, os

API = os.getenv("BACKEND_URL", "http://localhost:8000/ingest")
SLEEP = float(os.getenv("SIM_SLEEP", "1.0"))

SENSORS = [
    {"id": "S_SURAT", "lat": 21.1702, "lon": 72.8311},
    {"id": "S_MUMBAI", "lat": 19.0760, "lon": 72.8777},
    {"id": "S_CHENNAI", "lat": 13.0827, "lon": 80.2707},
]

def generate_value(tick, base=50):
    # baseline sinusoidal + noise
    return round(base + 6 * math.sin(tick / 10.0) + random.uniform(-2, 2), 2)

def run_loop():
    t = 0
    while True:
        for s in SENSORS:
            # sometimes inject anomaly
            if random.random() < 0.05:
                val = generate_value(t) + random.choice([20, 30, -25])
            else:
                val = generate_value(t)
            payload = {
                "sensor_id": s["id"],
                "lat": s["lat"],
                "lon": s["lon"],
                "value": val,
                "ts": time.time()
            }
            try:
                r = requests.post(API, json=payload, timeout=3)
                print(f"POST {s['id']} -> {val}  status:{r.status_code}")
            except Exception as e:
                print("Post error:", e)
        t += 1
        time.sleep(SLEEP)

if __name__ == "__main__":
    print("Starting simulator ->", API)
    run_loop()
