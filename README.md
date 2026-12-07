# CarCare
A basic vehicle maintenance tracker prototype using React, TypeScript, FastAPI and SQLite.

## V0.1
Add, view and delete vehicles with persistent local storage. This is a local development prototype, not a production deployment. Use fictional data only.

## Run on Windows (PowerShell)
From the repository root, open two terminals.

Backend:
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```
Frontend:
```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```
Open http://localhost:5173. API documentation: http://localhost:8000/docs.

## Planned improvements
Vehicle editing, registration and VIN, maintenance records, service predictions, analytics, automated tests, Docker and cloud deployment.
