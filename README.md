# Full-Stack CRRUD App: Book Manager

A **FastAPI + SQLModel (SQLite)** backend API and a separate **Flask + Jinja** frontend that talks to it only over HTTP.

```
crud-project/
├── backend/                 # Part 1: REST API
│   ├── app/
│   │   ├── main.py          # FastAPI app + startup
│   │   ├── database.py      # SQLite engine + session dependency
│   │   ├── models.py        # Book model + Pydantic/SQLModel schemas (validation)
│   │   └── routers/books.py # The 5 CRRUD endpoints
│   ├── tests/test_books.py  # Part 3: unit tests
│   └── requirements.txt
├── frontend/                # Part 2: Web UI
│   ├── app.py               # Flask routes
│   ├── api_client.py        # Every HTTP call to the API (no DB access)
│   ├── templates/           # Jinja pages: list, detail, form
│   ├── static/style.css
│   └── requirements.txt
└── ruff.toml                # Lint/format config
```

## API Endpoints

| Operation | Method | URL | Success |
|-----------|--------|-----|---------|
| Create    | POST   | `/books/`          | 201 |
| Read All  | GET    | `/books/`          | 200 |
| Read One  | GET    | `/books/{id}`      | 200 (404 if missing) |
| Update    | PATCH  | `/books/{id}`      | 200 |
| Delete    | DELETE | `/books/{id}`      | 204 |

Validation: title/author required, year 0–2100, rating 0–5. Bad data returns **422**.

## Running It

Use two terminals.

**Terminal 1: backend**
```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
API: http://127.0.0.1:8000 · Interactive docs: http://127.0.0.1:8000/docs

**Terminal 2: frontend**
```bash
cd frontend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Web app: http://127.0.0.1:5000

## Tests

```bash
cd backend
pytest -v
```
The tests use a separate in-memory database, so your real `books.db` is never touched. Each test checks the status code **and** the returned data.

## Lint

```bash
ruff check .
ruff format --check .
```
