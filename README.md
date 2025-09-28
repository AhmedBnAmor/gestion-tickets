# Ticket Management API

Mini REST API for managing support tickets built with FastAPI.

## Features
- Create, list, retrieve, update and close tickets
- In-memory SQLite database (no persistence after restart)
- Pydantic models for validation
- Automatic interactive documentation at `/docs` (Swagger UI)
- Unit tests with pytest & coverage (>=80%)
- Container-ready (Dockerfile provided)
- Linting & formatting with Ruff

## Endpoints
| Method | Path                     | Description       |
|--------|--------------------------|-------------------|
| POST   | /tickets/                | Create a ticket   |
| GET    | /tickets/                | List all tickets  |
| GET    | /tickets/{ticket_id}     | Retrieve a ticket |
| PUT    | /tickets/{ticket_id}     | Modify ticket     |
| PATCH  | /tickets/{ticket_id}/close | Close a ticket    |


## Ticket Model
| Field       | Type      | Description                         |
|-------------|-----------|-------------------------------------|
| id          | int       | Auto-increment primary key          |
| title       | str       | Ticket title                        |
| description | str       | Detailed description                |
| status      | enum      | one of: `open`, `stalled`, `closed` |
| created_at  | datetime  | UTC timestamp                       |



## Quickstart (Local)
### 1. Install dependencies
```bash
python -m venv .venv
source .venv/bin/activate  # (Windows: .venv\\Scripts\\activate)
pip install -r requirements.txt
```

### 2. Run the API
```bash
uvicorn main:app --reload
```
Visit: http://127.0.0.1:8000/docs and try the endpoints through Swagger doc.

### 3. Run Tests with Coverage
```bash
pytest
```
The configuration (`pytest.ini`) enforces coverage >= 80%.

## Run with Docker
### Build image
```bash
docker build -t tickets-api .
```

### Run container
```bash
docker run --rm -p 8000:8000 tickets-api
```
Visit: http://127.0.0.1:8000/docs and try the endpoints through Swagger doc.



## Linting & Formatting (Ruff)
Ruff is configured via `ruff.toml`.

Run lint checks:
```bash
ruff check .
```

Auto-fix simple issues:
```bash
ruff check . --fix
```

Format code:
```bash
ruff format .
```

## Examples
