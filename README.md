# CarCare – Vehicle Maintenance Tracker

CarCare is a web application that allows users to manage their vehicles, maintenance records and expenses. It also provides maintenance predictions based on previous service records and current vehicle mileage.

## Live Application

- Frontend: https://carcare-frontend.onrender.com
- Backend: https://carcare-vxxy.onrender.com
- API Documentation: https://carcare-vxxy.onrender.com/docs

## Features

- User registration and login
- Vehicle and maintenance record CRUD
- Dashboard and expense tracking
- Maintenance predictions and service alerts
- Input validation and user access control
- Automated testing
- Docker and PostgreSQL integration
- Cloud deployment

## Technologies

- **Frontend:** React, TypeScript, Bootstrap, Recharts
- **Backend:** Python, FastAPI, SQLAlchemy
- **Database:** SQLite and PostgreSQL
- **Authentication:** JWT and Argon2
- **Testing:** pytest
- **CI/CD:** GitHub Actions
- **Deployment:** Docker and Render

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

## Testing

```bash
cd backend
python -m pytest tests/ -v
```

The tests cover CRUD operations, validation, authentication, access control and maintenance calculations.

## Maintenance Library

The custom Python library calculates upcoming service dates, remaining mileage, overdue services and total maintenance costs.

Service intervals are general estimates and are not manufacturer-specific.

## CI/CD and Cloud Deployment

GitHub Actions automatically runs backend tests, builds the frontend and validates Docker images.

The application is deployed on Render using a React Static Site, FastAPI Docker Web Service and managed PostgreSQL database.

Automatic deployment is configured to follow successful CI checks.

## Development History

| Version | Description |
|---|---|
| V0.1 | Initial application prototype |
| V0.2 | Database, REST API and CRUD operations |
| V0.3 | Authentication and maintenance library |
| V0.4 | Dashboard and frontend improvements |
| V0.5 | Docker, PostgreSQL, CI/CD and cloud deployment |

## Future Improvements

- Vehicle history API integration
- Manufacturer-specific service intervals
- Maintenance reminder notifications
- Additional security and performance testing