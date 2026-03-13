from fastapi import APIRouter, Depends, Query, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from .database import get_db
from .repository import BookRepository
from .schemas import Book, BookCreate
from uuid import UUID
from typing import List

router = APIRouter(prefix="/books", tags=["Books"])

@router.get("/", response_model=List[Book])
async def get_all(
    limit: int = Query(10, ge=1),
    offset: int = Query(0, ge=0),
    db: AsyncSession = Depends(get_db)
):
    repo = BookRepository(db)
    return await repo.get_all(limit, offset)

@router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
async def create(book_in: BookCreate, db: AsyncSession = Depends(get_db)):
    repo = BookRepository(db)
    return await repo.add(book_in.model_dump())

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete(book_id: UUID, db: AsyncSession = Depends(get_db)):
    repo = BookRepository(db)
    await repo.delete(book_id)