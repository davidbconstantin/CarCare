# CarCare – Vehicle Maintenance Tracker

## Project Overview

CarCare is a web application designed to help vehicle owners manage their vehicles, maintenance records and expenses in one place.

The application uses a React frontend connected to a FastAPI REST API, with SQLAlchemy and SQLite for database management.

## Current Version – V0.3

### Implemented Features

- User registration, login and logout.
- Secure password hashing using Argon2.
- JWT authentication with a 30-minute expiration time.
- Protected API endpoints and user-specific data.
- Add, view, update and delete vehicles.
- Store registration numbers, VINs and vehicle mileage.
- Add, view, update and delete maintenance records.
- Filter maintenance records by vehicle.
- Cascade deletion of associated maintenance records.
- Dashboard displaying vehicle count, record count and total expenses.
- Server-side input validation.
- Responsive frontend layout.
- Automated backend testing.

### Maintenance Prediction Library

- Calculate recommended future service dates and mileage.
- Calculate remaining kilometres and days until the next service.
- Identify overdue maintenance services.
- Calculate total maintenance expenses.
- Identify the latest maintenance record for each service type.

## Technologies Used

- Backend: Python, FastAPI, SQLAlchemy, SQLite and Pydantic.
- Frontend: React, TypeScript, Vite and CSS.
- Security: Argon2, JWT and Python-dotenv.
- Testing: Pytest and FastAPI TestClient.
- Version Control: Git and GitHub.

## Running the Backend

Navigate to the backend directory and install the dependencies.

```bash
cd backend
python -m pip install -r requirements.txt
```

Create a `.env` file using `.env.example` as a reference.

Generate a secret key using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Add the generated key to the `.env` file as `SECRET_KEY`.

Start the backend server:

```bash
python -m uvicorn app.main:app --reload
```

API documentation: http://localhost:8000/docs

## Running the Frontend

Open a separate terminal from the project root.

```bash
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:5173

## Automated Testing

The automated test suite covers vehicle and maintenance CRUD operations, input validation, authentication, access control, database relationships and maintenance predictions.

Run the tests from the backend directory:

```bash
python -m pytest tests/ -v
```

A separate temporary SQLite database is used during testing to prevent changes to the development database. All automated tests passed during local development.

## Version History

### V0.1 – Initial Prototype
- Initial frontend, backend and basic vehicle management.

### V0.2 – Database and REST API
- SQLAlchemy integration, complete CRUD operations and automated API testing.

### V0.3 – Authentication and Maintenance Predictions
- User authentication, access control, custom maintenance library and extended automated testing.

## V0.4 - Frontend Dashboard and Analytics

This version improves the frontend interface and introduces separate pages for vehicle management, maintenance records, expenses and service alerts.

### Implemented Features

- Responsive sidebar navigation.
- Dashboard with vehicle and maintenance statistics.
- Monthly expense charts using Recharts.
- Expense filtering by vehicle.
- Total and average maintenance cost calculations.
- Service predictions based on maintenance history.
- Visual indicators for upcoming and overdue services.
- Reusable React components.
- Bootstrap styling and Lucide icons.

The frontend communicates with the FastAPI backend through REST API requests. Existing authentication and access control remain in place.

### Remaining Development

- Docker containerisation.
- PostgreSQL production database.
- Automated CI/CD pipeline using GitHub Actions.
- AWS infrastructure using Terraform.
- Cloud deployment and final application testing.

## Current Limitations

Maintenance predictions use predefined service intervals rather than manufacturer-specific recommendations. Authentication tokens are stored in memory, requiring users to log in again after refreshing. Logout does not revoke previously issued tokens.

The application is currently intended for local development. Cloud deployment and external vehicle history integration are planned for later versions.