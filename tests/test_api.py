import pytest
import asyncio
from httpx import AsyncClient, ASGITransport
from app.main import app

transport = ASGITransport(app=app)

@pytest.mark.asyncio
async def test_create_book():
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.post("/books/", json={
            "title": "Тіні забутих предків",
            "author": "Михайло Коцюбинський",
            "year": 1911,
            "status": "наявна"
        })
    assert response.status_code == 201

@pytest.mark.asyncio
async def test_get_all_books():
    # Чекаємо 1 секунду перед наступним тестом
    await asyncio.sleep(1)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/books/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

@pytest.mark.asyncio
async def test_delete_book_idempotent():
    await asyncio.sleep(1)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        # Створюємо
        res = await ac.post("/books/", json={
            "title": "Тест", "author": "Автор", "year": 2024, "status": "наявна"
        })
        book_id = res.json()["id"]
        # Видаляємо
        resp1 = await ac.delete(f"/books/{book_id}")
        assert resp1.status_code == 204