# CarCare – Vehicle Maintenance Tracker

## Project Overview

CarCare is a web application designed to help vehicle owners manage their vehicles, maintenance records and expenses in one place.

The application uses a React frontend connected to a FastAPI REST API, with SQLAlchemy and SQLite for database management.

## Current Version – V0.2

### Implemented Features

- Add, view, update and delete vehicles.
- Store vehicle registration numbers, VINs and mileage.
- Add, view, update and delete maintenance records.
- Filter maintenance records by vehicle.
- Automatically delete associated maintenance records when a vehicle is deleted.
- Display vehicle count, maintenance record count and total expenses.
- Server-side input validation.
- Responsive frontend layout.
- Automated backend tests using Pytest.

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- React
- TypeScript
- Vite
- CSS
- Pytest
- Git and GitHub

## Running the Backend

Navigate to the backend directory.

```bash
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

API documentation: http://localhost:8000/docs

## Running the Frontend

Navigate to the frontend directory.

```bash
npm install
npm run dev
```

Frontend: http://localhost:5173

## Testing

The backend contains 25 automated test cases covering vehicle management, maintenance management, input validation, database relationships and API availability.

Run the tests from the backend directory:

```bash
python -m pytest tests/ -v
```

A separate temporary SQLite database is used during testing to prevent changes to the main application database.

## Version History

### V0.1 – Initial Prototype

- Initial frontend and backend implementation.
- Basic vehicle creation, viewing and deletion.
- Local SQLite database.

### V0.2 – Database and REST API

- SQLAlchemy database integration.
- Complete vehicle and maintenance CRUD operations.
- Database relationships and cascade deletion.
- Input validation.
- Automated API testing.
- Updated frontend with maintenance management.

## Planned Features

- User registration and login.
- User-specific vehicle management.
- Maintenance prediction library.
- Registration-based vehicle history checker.
- Expense charts and improved dashboard.
- Docker containerisation.
- PostgreSQL database.
- AWS cloud deployment.
- Automated CI/CD pipeline.

## Current Limitations

The current version is intended for local development and does not yet include authentication or access control. External vehicle history services and cloud deployment will be introduced in later versions.