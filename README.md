# Backend Developer Assessment

A data pipeline built with 3 Docker services that ingest, 
store, and serve customer data.

## Architecture
```
Flask (Mock Data) → FastAPI + dlt (Pipeline) → PostgreSQL (Storage)
```

## Tech Stack

- **Flask** — Mock customer data server
- **FastAPI** — Data ingestion pipeline
- **dlt (data load tool)** — Data pipeline and upsert handling
- **PostgreSQL** — Data storage
- **SQLAlchemy** — ORM and database models
- **Docker + Docker Compose** — Containerization

## Prerequisites

- Docker Desktop running
- Git

## Setup & Run

### Start all services
```bash
docker-compose up --build
```

Wait until you see:
```
pipeline-service | INFO: Application startup complete.
```

## API Endpoints

### Flask Mock Server — port 5000

| Endpoint | Method | Description |
|---|---|---|
| /api/health | GET | Health check |
| /api/customers | GET | Paginated customer list |
| /api/customers/{id} | GET | Single customer |

### FastAPI Pipeline — port 8000

| Endpoint | Method | Description |
|---|---|---|
| /api/ingest | POST | Ingest Flask data into PostgreSQL via dlt |
| /api/customers | GET | Paginated customers from database |
| /api/customers/{id} | GET | Single customer from database |

## Usage

### 1. Ingest data from Flask into PostgreSQL
```bash
curl -X POST http://localhost:8000/api/ingest
```
Expected response:
```json
{"status": "success", "records_processed": 20}
```

### 2. Get paginated customers
```bash
curl http://localhost:8000/api/customers?page=1&limit=5
```

### 3. Get single customer
```bash
curl http://localhost:8000/api/customers/CUST001
```

### 4. Interactive API Docs
FastAPI auto-generates full API documentation at:
```
http://localhost:8000/docs
```

## Project Structure
```
project-root/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
    ├── main.py
    ├── models/customer.py
    ├── services/ingestion.py
    ├── database.py
    ├── Dockerfile
    └── requirements.txt
```