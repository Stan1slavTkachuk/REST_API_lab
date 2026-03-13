from uuid import UUID, uuid4
from .models import db_books
from typing import List, Optional, Dict

class BookRepository:
    async def get_all(self) -> List[Dict]:
        return db_books

    async def get_by_id(self, book_id: UUID) -> Optional[Dict]:
        return next((book for book in db_books if book["id"] == book_id), None)

    async def add(self, book_data: Dict) -> Dict:
        book_data["id"] = uuid4()
        db_books.append(book_data)
        return book_data

    async def delete(self, book_id: UUID) -> bool:
        global db_books
        initial_len = len(db_books)
        db_books[:] = [b for b in db_books if b["id"] != book_id]
        return len(db_books) < initial_len