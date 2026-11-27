"""All HTTP calls to the backend API live here. The frontend never touches the database."""

import os

import requests

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")
TIMEOUT = 5


def get_books() -> list[dict]:
    r = requests.get(f"{API_URL}/books/", timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()


def get_book(book_id: int) -> dict | None:
    r = requests.get(f"{API_URL}/books/{book_id}", timeout=TIMEOUT)
    if r.status_code == 404:
        return None
    r.raise_for_status()
    return r.json()


def create_book(data: dict) -> requests.Response:
    return requests.post(f"{API_URL}/books/", json=data, timeout=TIMEOUT)


def update_book(book_id: int, data: dict) -> requests.Response:
    return requests.patch(f"{API_URL}/books/{book_id}", json=data, timeout=TIMEOUT)


def delete_book(book_id: int) -> requests.Response:
    return requests.delete(f"{API_URL}/books/{book_id}", timeout=TIMEOUT)
