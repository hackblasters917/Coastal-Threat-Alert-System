CTAS — Coastal Threat Alert System (Hackathon PoC)

Project structure:
- backend/
  - main.py        # FastAPI backend
  - requirements.txt
  - simulator.py   # sensor simulator (optional)
- frontend/
  - package.json
  - src/           # React app: App.js, index.js, CSS

Quick run (local, Windows/macOS/Linux)

1) Create and activate Python venv (recommended)
   cd backend
   python -m venv ../env
   # Windows:
   ..\env\Scripts\activate
   # macOS / Linux:
   # source ../env/bin/activate

2) Install backend deps:
   pip install -r requirements.txt

3) Start backend:
   python -m uvicorn main:app --reload --port 8000

4) In a new terminal, run simulator (optional)
   # from backend folder (or project root)
   python simulator.py
   The simulator will POST readings to http://localhost:8000/ingest

5) Frontend:
   cd ../frontend
   npm install
   npm start
   Open http://localhost:3000

Notes:
- Backend uses in-memory stores for demo. Restarting backend clears alerts.
- To send SMS instead of console logs, integrate Twilio and call its API in run_detection().
