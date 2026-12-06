# Expense Tracker

A personal expense tracking API built with FastAPI and SQLAlchemy.

## Features
- Add, list and delete expenses
- Interactive API documentation (Swagger UI)

## Tech stack
- Python 3.12
- FastAPI
- SQLAlchemy + SQLite

## Run locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Then open http://127.0.0.1:8000/docs to try the API.

## Roadmap
- [ ] Update expenses (PUT)
- [ ] Filter by category and date
- [ ] Automated tests
- [ ] User accounts (JWT)
- [ ] Dashboard with charts
- [ ] AI-powered categorization
