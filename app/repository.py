from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from .models import BookModel
from uuid import UUID
from typing import List

class BookRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all(self, limit: int, offset: int) -> List[BookModel]:
        query = select(BookModel).offset(offset).limit(limit)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def get_by_id(self, book_id: UUID):
        query = select(BookModel).where(BookModel.id == book_id)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def add(self, book_data: dict):
        new_book = BookModel(**book_data)
        self.session.add(new_book)
        await self.session.commit()
        await self.session.refresh(new_book)
        return new_book

    async def delete(self, book_id: UUID):
        query = delete(BookModel).where(BookModel.id == book_id)
        await self.session.execute(query)
        await self.session.commit()