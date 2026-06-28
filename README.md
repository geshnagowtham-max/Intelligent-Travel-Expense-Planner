# Intelligent Travel & Expense Planner — Setup Guide

This project is a premium commercial-grade travel and expense planning application powered by React (Vite + Tailwind CSS) on the frontend and Python (Flask + SQLAlchemy + MySQL) on the backend.

---

## Workspace Layout

```
travel-expense-planner/
├── backend/                 # Python Flask API Server
│   ├── app.py               # Application entrypoint
│   ├── config.py            # Environment configurations
│   ├── models/              # SQLAlchemy Database models
│   ├── routes/              # Flask Blueprint routers
│   ├── services/            # Decoupled business logic & API services
│   ├── repositories/        # Database CRUD layer
│   └── requirements.txt     # Python packages
│
└── frontend/                # React Vite SPA Client
    ├── src/                 # Source components and pages
    └── package.json         # Node dependencies
```

---

## Prerequisites

1. **Python**: Python 3.10+ installed
2. **Node.js**: Node 18+ installed
3. **MySQL**: A running MySQL server instance (or you can use testing SQLite configurations out-of-the-box by setting `FLASK_ENV=testing` in `.env`).

---

## Backend Quick Start

1. **Navigate to the backend directory**:
   ```bash
   cd backend
   ```

2. **Configure Environment Variables**:
   Create a `.env` file in the `backend/` directory and configure your keys:
   ```env
   FLASK_ENV=development
   SECRET_KEY=generate_a_secure_secret_key
   JWT_SECRET_KEY=generate_a_secure_jwt_secret_key
   
   # MySQL Connection Url
   DATABASE_URL=mysql+pymysql://root:password@localhost:3306/travel_planner
   
   # External API Keys (Leave blank to use mock/demo data automatically)
   SERPAPI_KEY=
   GOOGLE_MAPS_API_KEY=
   TRIPADVISOR_API_KEY=
   GEMINI_API_KEY=
   
   DEFAULT_CURRENCY=USD
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize/Migrate Database**:
   Make sure you have created the target database `travel_planner` in MySQL:
   ```sql
   CREATE DATABASE travel_planner;
   ```
   Then run database migrations to create the tables:
   ```bash
   flask db init
   flask db migrate -m "Initial schema setup"
   flask db upgrade
   ```

5. **Start Flask API Server**:
   ```bash
   flask run --port=5000
   ```
   The backend API will run at `http://localhost:5000/api`.

---

## Frontend Quick Start

1. **Navigate to the frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install Node Packages**:
   ```bash
   npm install
   ```

3. **Start the Development Server**:
   ```bash
   npm run dev
   ```
   The client application will run at `http://localhost:5173`. Open this URL in your web browser.

---

## Key Features Checklist

- **AI Round Trip Planner**: Input departure, destination, date range, travelers, class, budget, and preference.
- **Flight & Accommodation Cards**: Detailed pricing, carrier details, check-in schedules, star ratings, and review statistics.
- **Local Transportation Engine**: Computes Metro, bike, taxi, and walking cost estimates tailored to length of stay.
- **Budget Dashboard Analytics**: Visual charts showing remaining budget and category breakdowns (Pie/Progress indicators).
- **Interactive Route Map**: Renders origin-to-destination routes with nearby spots (restaurants, transport terminals).
- **Traveler Reviews**: Shows TripAdvisor review statistics and comments.
- **Itinerary Timeline**: Interactive timeline showing time slots, descriptions, costs, and customizable activities.
- **PDF & CSV Export**: Downloads structured spreadsheets or summaries of the planned vacation package.
