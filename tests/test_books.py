import pytest
from app import create_app
from repository.book_repository import books


@pytest.fixture
def client():
    books.clear()
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client

    books.clear()


def test_create_book(client):
    response = client.post("/books", json={
        "title": "Clean Code",
        "author": "Robert Martin",
        "description": "Book about clean code",
        "status": "available",
        "year": 2008
    })

    assert response.status_code == 201
    data = response.get_json()
    assert data["title"] == "Clean Code"
    assert "id" in data


def test_get_all_books_with_limit_offset_pagination(client):
    for i in range(5):
        client.post("/books", json={
            "title": f"Book {i}",
            "author": "Author",
            "description": "Description",
            "status": "available",
            "year": 2020 + i
        })

    response = client.get("/books?limit=2&offset=1")

    assert response.status_code == 200
    assert len(response.get_json()) == 2


def test_get_book_by_id(client):
    created = client.post("/books", json={
        "title": "Book One",
        "author": "Author One",
        "description": "Description",
        "status": "available",
        "year": 2021
    })

    book_id = created.get_json()["id"]

    response = client.get(f"/books/{book_id}")

    assert response.status_code == 200
    assert response.get_json()["id"] == book_id


def test_get_book_by_wrong_id_returns_404(client):
    response = client.get("/books/11111111-1111-1111-1111-111111111111")

    assert response.status_code == 404


def test_delete_book_is_idempotent(client):
    book_id = "11111111-1111-1111-1111-111111111111"

    response1 = client.delete(f"/books/{book_id}")
    response2 = client.delete(f"/books/{book_id}")

    assert response1.status_code == 204
    assert response2.status_code == 204


def test_filter_by_status(client):
    client.post("/books", json={
        "title": "Available Book",
        "author": "Author",
        "description": "Description",
        "status": "available",
        "year": 2020
    })

    client.post("/books", json={
        "title": "Issued Book",
        "author": "Author",
        "description": "Description",
        "status": "issued",
        "year": 2021
    })

    response = client.get("/books?status=available")

    assert response.status_code == 200
    assert len(response.get_json()) == 1
    assert response.get_json()[0]["status"] == "available"


def test_sort_by_year(client):
    client.post("/books", json={
        "title": "New Book",
        "author": "Author",
        "description": "Description",
        "status": "available",
        "year": 2023
    })

    client.post("/books", json={
        "title": "Old Book",
        "author": "Author",
        "description": "Description",
        "status": "available",
        "year": 2000
    })

    response = client.get("/books?sort_by=year")

    assert response.status_code == 200
    assert response.get_json()[0]["year"] == 2000


def test_validation_error(client):
    response = client.post("/books", json={
        "title": "",
        "author": "Author",
        "description": "Description",
        "status": "wrong",
        "year": 999
    })

    assert response.status_code == 400
