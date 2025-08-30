Backend (FastAPI) for CTAS hack PoC.
Endpoints:
- POST /ingest
- GET /alerts
- POST /alerts/{id}/ack
- GET /health
Run (dev):
pip install -r requirements.txt
uvicorn app:app --reload --host 0.0.0.0 --port 8000
