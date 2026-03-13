from pydantic import BaseModel, Field, ConfigDict # Додав ConfigDict для нових версій Pydantic
from uuid import UUID
from enum import Enum
from typing import Optional

class BookStatus(str, Enum):
    AVAILABLE = "наявна"
    ISSUED = "видана"

class BookBase(BaseModel):
    title: str = Field(..., min_length=1)
    author: str = Field(..., min_length=1)
    description: Optional[str] = None
    year: int = Field(..., gt=0)
    status: BookStatus = BookStatus.AVAILABLE

class BookCreate(BookBase):
    pass

class Book(BookBase):
    id: UUID

    # Цей блок МАЄ бути тут, щоб Pydantic міг читати дані з SQLAlchemy
    model_config = ConfigDict(from_attributes=True)