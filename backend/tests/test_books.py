"""Unit tests: one or more per CRRUD operation, checking status code AND data."""

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.database import get_session
from app.main import app

SAMPLE = {
    "title": "The Hobbit",
    "author": "J.R.R. Tolkien",
    "year": 1937,
    "genre": "Fantasy",
    "rating": 4.8,
}


@pytest.fixture(name="client")
def client_fixture():
    """Fresh in-memory database for every test, so tests never touch books.db."""
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(engine)

    def get_test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    yield TestClient(app)
    app.dependency_overrides.clear()


def create_sample(client: TestClient, **overrides) -> dict:
    return client.post("/books/", json={**SAMPLE, **overrides}).json()


# ---------- Create ----------
def test_create_book(client: TestClient):
    response = client.post("/books/", json=SAMPLE)
    assert response.status_code == 201
    data = response.json()
    assert data["id"] is not None
    for key, value in SAMPLE.items():
        assert data[key] == value


def test_create_book_invalid_data(client: TestClient):
    response = client.post("/books/", json={"title": "", "author": "X", "year": 2000})
    assert response.status_code == 422


# ---------- Read All ----------
def test_read_all_books(client: TestClient):
    create_sample(client)
    create_sample(client, title="Dune", author="Frank Herbert", year=1965)
    response = client.get("/books/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert {b["title"] for b in data} == {"The Hobbit", "Dune"}


# ---------- Read One ----------
def test_read_one_book(client: TestClient):
    created = create_sample(client)
    response = client.get(f"/books/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created


def test_read_one_book_not_found(client: TestClient):
    response = client.get("/books/999")
    assert response.status_code == 404


# ---------- Update ----------
def test_update_book(client: TestClient):
    created = create_sample(client)
    response = client.patch(f"/books/{created['id']}", json={"rating": 3.5, "genre": "Classic"})
    assert response.status_code == 200
    data = response.json()
    assert data["rating"] == 3.5
    assert data["genre"] == "Classic"
    assert data["title"] == SAMPLE["title"]  # untouched fields stay the same
    # Confirm the change was saved
    assert client.get(f"/books/{created['id']}").json()["rating"] == 3.5


# ---------- Delete ----------
def test_delete_book(client: TestClient):
    created = create_sample(client)
    response = client.delete(f"/books/{created['id']}")
    assert response.status_code == 204
    assert client.get(f"/books/{created['id']}").status_code == 404
    assert client.get("/books/").json() == []
