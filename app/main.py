from fastapi import FastAPI
from app.api import router
from app.database import engine, Base # Імпортуємо двигун та базовий клас моделей

app = FastAPI(title="Library API")

# Ця функція запускається один раз при старті додатка
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        # Створюємо всі таблиці, які описані в models.py
        await conn.run_sync(Base.metadata.create_all)

app.include_router(router)