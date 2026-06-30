# FastAPI CRUD Boilerplate

A minimal, ready-to-run FastAPI project demonstrating full **CRUD** (Create, Read, Update, Delete)
operations using SQLAlchemy + SQLite.

## Project structure

```
fastapi-crud-boilerplate/
├── app/
│   ├── main.py          # FastAPI app entrypoint
│   ├── database.py      # DB engine/session setup
│   ├── models.py        # SQLAlchemy ORM models
│   ├── schemas.py       # Pydantic request/response schemas
│   ├── crud.py          # DB query/CRUD logic
│   └── routers/
│       └── items.py     # /items CRUD endpoints
├── requirements.txt
└── README.md
```

## Setup & run

```bash
# 1. Create a virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the server
uvicorn app.main:app --reload
```

Then open:
- **API**: http://127.0.0.1:8000
- **Interactive docs (Swagger)**: http://127.0.0.1:8000/docs

## Endpoints

| Method | Path           | Description        |
|--------|----------------|---------------------|
| POST   | /items/        | Create a new item   |
| GET    | /items/        | List items          |
| GET    | /items/{id}    | Get a single item   |
| PUT    | /items/{id}    | Update an item      |
| DELETE | /items/{id}    | Delete an item       |

## Notes

- Uses SQLite (`app.db`) by default — zero config needed. Swap `SQLALCHEMY_DATABASE_URL` in
  `app/database.py` for Postgres/MySQL in production.
- Add new resources by copying the `models.py` / `schemas.py` / `crud.py` / `routers/items.py`
  pattern for each new entity.
