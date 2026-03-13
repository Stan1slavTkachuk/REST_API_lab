from .repository import BookRepository
from .schemas import BookStatus
from typing import Optional

class BookService:
    def __init__(self):
        self.repo = BookRepository()

    async def get_books(self, author: Optional[str], status: Optional[BookStatus], sort_by: Optional[str]):
        books = await self.repo.get_all()
        
        if author:
            books = [b for b in books if author.lower() in b["author"].lower()]
        if status:
            books = [b for b in books if b["status"] == status]
            
        if sort_by in ["title", "year"]:
            books = sorted(books, key=lambda x: x[sort_by])
            
        return books