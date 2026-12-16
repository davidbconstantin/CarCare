# CarCare – Vehicle Maintenance Tracker

CarCare is a web application that allows users to manage their vehicles, maintenance records and expenses. It also provides maintenance predictions based on previous service records and current vehicle mileage.

## Features

- User registration and login
- Vehicle and maintenance record CRUD
- Dashboard and expense tracking
- Maintenance predictions and service alerts
- Input validation and user access control
- Automated testing
- Docker and PostgreSQL integration
- GitHub Actions CI pipeline

## Technologies

- **Frontend:** React, TypeScript, Bootstrap, Recharts
- **Backend:** Python, FastAPI, SQLAlchemy
- **Database:** SQLite and PostgreSQL
- **Authentication:** JWT and Argon2
- **Testing:** pytest
- **Deployment:** Docker, GitHub Actions and Render

## Running Locally

### Backend

```bash
cd backend
pip install -r requirements.txt
```

Create a `.env` file inside the backend directory with a generated `SECRET_KEY`.

```bash
python -m uvicorn app.main:app --reload
```

API documentation: http://localhost:8000/docs

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173

## Running with Docker

Create a `.env` file in the main project directory using `.env.example` as a reference.

```bash
docker compose up --build -d
```

Open http://localhost

To stop the application:

```bash
docker compose down
```

## Testing

```bash
cd backend
python -m pytest tests/ -v
```

The tests cover CRUD operations, validation, authentication, access control and maintenance calculations.

## Maintenance Library

The custom maintenance library calculates upcoming service dates, remaining mileage, overdue services and total maintenance costs.

Service intervals are general estimates and are not manufacturer-specific.

## CI/CD and Deployment

GitHub Actions is configured to automatically run backend tests, build the frontend and validate Docker images.

Render was selected for cloud deployment using a React Static Site, FastAPI Web Service and PostgreSQL database.

Cloud deployment and CI verification are currently in progress.

## Development History

| Version | Description |
|---|---|
| V0.1 | Initial application prototype |
| V0.2 | Database, REST API and CRUD operations |
| V0.3 | Authentication and maintenance library |
| V0.4 | Dashboard and frontend improvements |
| V0.5 | Docker, PostgreSQL and CI/CD preparation |

## Development Evidence

Additional development screenshots and testing evidence will be stored in `docs/development-evidence/`.

## Future Improvements

- Vehicle history API integration
- Manufacturer-specific service intervals
- Maintenance reminder notifications
- Additional security and performance testing