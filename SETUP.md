# Setup Guide

A FastAPI service for storing GitHub user reactions, backed by PostgreSQL (production) or SQLite (tests).

---

## Environment Variables

The `.env` file at the project root is used by both Docker Compose and the app.

```
POSTGRES_USER=foundever
POSTGRES_PASSWORD=postgres
POSTGRES_DB=foundever_db
DATABASE_URL=postgresql+asyncpg://foundever:postgres@postgres:5432/foundever_db
```

> **Note:** The `DATABASE_URL` host (`postgres`) matches the Docker Compose service name. When running locally without Docker, update it to `localhost`.

---

## Running with Docker Compose (Recommended)

This starts both the PostgreSQL database and the FastAPI application.

```bash
# Build and start all services
docker compose up --build

# Run in detached mode
docker compose up --build -d

# Stop all services
docker compose down

# Stop and remove volumes (wipes the database)
docker compose down -v
```

The API will be available at **http://localhost:8000**.

Interactive API docs (Swagger UI): **http://localhost:8000/docs**



## Running Tests

Tests use **SQLite** (via `aiosqlite`) by default — no database setup required.

### 1. Install test dependencies

```bash
pip install -e ".[test]"
```

### 2. Run the test suite

```bash
pytest
```

### Run with verbose output

```bash
pytest -v
```

### Run against a real PostgreSQL database (optional)

Set the `TEST_DATABASE_URL` environment variable before running:

```bash
# Windows (PowerShell)
$env:TEST_DATABASE_URL = "postgresql+asyncpg://foundever:postgres@localhost:5432/foundever_db"
pytest

# macOS / Linux
TEST_DATABASE_URL="postgresql+asyncpg://foundever:postgres@localhost:5432/foundever_db" pytest
```

---

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/` | Health check |
| `GET` | `/users` | List all users |
| `GET` | `/users/{user_id}` | Get a user by ID |
| `POST` | `/users` | Create a new user |
| `PUT` | `/users/{user_id}` | Update an existing user |
| `DELETE` | `/users/{user_id}` | Delete a user |

### Example: Create a User

```bash
curl -X POST http://localhost:8000/users \
  -H "Content-Type: application/json" \
  -d '{
    "id": 1,
    "login": "alice",
    "role": "internal",
    "last_reacted": "2024-01-01T10:00:00Z",
    "reactions": {
      "plus_one": 3,
      "minus_one": 0,
      "laugh": 1,
      "confused": 0,
      "heart": 2,
      "hooray": 0,
      "rocket": 0,
      "eyes": 0
    }
  }'
```
