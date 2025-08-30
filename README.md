CTAS — Coastal Threat Alert System (Hack PoC)

Quick local run (Windows):
1) Prepare virtualenv (optional but recommended)
   python -m venv env
   env\Scripts\activate

2) Backend:
   cd backend
   pip install -r requirements.txt
   python -m uvicorn main:app --reload --port 8000

3) Simulator (new terminal):
   cd ..
   env\Scripts\activate
   python simulator.py

4) Frontend:
   cd frontend
   npx create-react-app .   # only once if not initialized
   npm install react-leaflet leaflet axios
   Replace src/App.js with provided code
   npm start

Docker quick run:
   docker compose up --build
This will run backend and simulator containers.
