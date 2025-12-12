# Interop OI Anomalie d'Adresse API

A production-quality FastAPI implementation of the Operator of Infrastructure (OI) API for managing address anomalies, aligned with Interop contract conventions.

## Features
- Contract-first, OpenAPI-compliant endpoints
- In-memory repository (easy to extend to DB)
- Pydantic validation, UUIDs, timestamps
- Logging and request correlation id middleware
- Standardized error responses
- 80%+ test coverage (pytest)
- Linting with ruff
- Dockerfile and Makefile for easy setup

## Project Structure
```
app/
  main.py
  api/
  schemas/
  domain/
  services/
  repositories/
  core/
docs/
tests/
```

## Setup
```sh
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```sh
uvicorn app.main:app --reload
```

## Test & Coverage
```sh
pytest --cov=app --cov-report=term-missing
```

## Lint
```sh
ruff app
```

## API Examples
### Create anomaly
```sh
curl -X POST http://localhost:8000/anomalies \
  -H 'Content-Type: application/json' \
  -d '{"oc_id": "OC1234", "address_id": "ADDR5678", "description": "Incorrect address mapping"}'
```
### Get anomaly
```sh
curl http://localhost:8000/anomalies/{anomaly_id}
```
### Cancel anomaly
```sh
curl -X POST http://localhost:8000/anomalies/{anomaly_id}/cancel
```

## OpenAPI Docs
Visit [http://localhost:8000/docs](http://localhost:8000/docs)

## Extending
- See `docs/jira_tickets.md` for future workflow and integration tickets.
