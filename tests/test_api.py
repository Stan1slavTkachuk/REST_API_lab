import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_book():
    response = client.post("/books/", json={
        "title": "Тіні забутих предків",
        "author": "Михайло Коцюбинський",
        "year": 1911,
        "status": "наявна"
    })
    assert response.status_code == 201
    assert response.json()["title"] == "Тіні забутих предків"

def test_get_all_books():
    response = client.get("/books/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_delete_book_idempotent():
    # Спочатку створюємо книгу для видалення
    res = client.post("/books/", json={
        "title": "Тестова книга", 
        "author": "Автор", 
        "year": 2024, 
        "status": "наявна"
    })
    book_id = res.json()["id"]
    
    # Видаляємо перший раз
    resp1 = client.delete(f"/books/{book_id}")
    assert resp1.status_code == 204
    
    # Видаляємо другий раз (ідемпотентність - нічого не "ламається", статус знову 204)
    resp2 = client.delete(f"/books/{book_id}")
    assert resp2.status_code == 204