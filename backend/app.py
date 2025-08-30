from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel
from collections import deque, defaultdict
from typing import Deque, List, Dict, Any
import statistics, time, os, uuid, datetime

app = FastAPI(title='CTAS Backend (Hack PoC)')

# Simple in-memory storage (for hackathon/demo)
RECENT_WINDOW = 20  # keep last N readings per sensor for rolling stats
readings: Dict[str, Deque[float]] = defaultdict(lambda: deque(maxlen=RECENT_WINDOW))
alerts: Dict[str, Dict[str, Any]] = {}

ZSCORE_THRESHOLD = float(os.getenv('Z_THRESHOLD', '3.0'))

class SensorReading(BaseModel):
    sensor_id: str
    ts: float  # unix epoch seconds
    value: float
    lat: float = None
    lon: float = None

def send_sms_via_console(to_number: str, msg: str):
    # Placeholder for Twilio or other SMS integration
    print(f"[SMS -> {to_number}] {msg}")

def maybe_alert(reading: SensorReading):
    q = readings[reading.sensor_id]
    q.append(reading.value)
    if len(q) < 5:
        return None
    mean = statistics.mean(q)
    stdev = statistics.pstdev(q) if statistics.pstdev(q) != 0 else 0.0
    z = 0.0 if stdev == 0 else (reading.value - mean) / stdev
    if abs(z) >= ZSCORE_THRESHOLD:
        aid = str(uuid.uuid4())
        severity = 'emergency' if abs(z) > (ZSCORE_THRESHOLD * 1.8) else 'warning'
        alert = {
            'id': aid,
            'sensor_id': reading.sensor_id,
            'ts': reading.ts,
            'value': reading.value,
            'zscore': z,
            'severity': severity,
            'lat': reading.lat,
            'lon': reading.lon,
            'message': f"Anomaly detected (z={z:.2f}) for sensor {reading.sensor_id}",
            'ack': False,
            'created_at': datetime.datetime.utcnow().isoformat() + 'Z'
        }
        alerts[aid] = alert
        # send SMS/console
        target = os.getenv('DEMO_SMS_TO', 'console')
        if target == 'console':
            send_sms_via_console('demo-number', alert['message'])
        else:
            # Here you would integrate Twilio client
            send_sms_via_console(target, alert['message'])
        return alert
    return None

@app.post('/ingest')
async def ingest(reading: SensorReading, background_tasks: BackgroundTasks):
    # store & check anomaly
    if not reading.sensor_id:
        raise HTTPException(status_code=400, detail='sensor_id required')
    background_tasks.add_task(maybe_alert, reading)
    return {'status': 'accepted', 'sensor_id': reading.sensor_id}

@app.get('/alerts')
def get_alerts():
    # return alerts sorted newest first
    out = sorted(list(alerts.values()), key=lambda a: a['created_at'], reverse=True)
    return {'count': len(out), 'alerts': out}

@app.post('/alerts/{alert_id}/ack')
def ack_alert(alert_id: str):
    if alert_id not in alerts:
        raise HTTPException(status_code=404, detail='alert not found')
    alerts[alert_id]['ack'] = True
    alerts[alert_id]['ack_ts'] = datetime.datetime.utcnow().isoformat() + 'Z'
    return {'status': 'acked', 'alert': alerts[alert_id]}

@app.get('/health')
def health():
    return {'status': 'ok'}
