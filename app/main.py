# -*- coding: utf-8 -*-
"""Точка входа FastAPI-приложения."""
import os
import sys
from contextlib import asynccontextmanager

# Позволяет запускать и как `uvicorn app.main:app`, и как `python app/main.py`
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI

from app.api import books, categories
from app.db.db import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Проверяем подключение к БД при старте (engine, SessionLocal настроены в app/db/db.py)
    with engine.connect() as conn:
        conn.exec_driver_sql("SELECT 1")
    yield


app = FastAPI(
    title="Bookstore API",
    description="Учебное API книжного магазина на FastAPI + SQLAlchemy + PostgreSQL.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/health", tags=["health"], summary="Проверка, что сервис жив")
def health():
    return {"status": "ok"}


app.include_router(categories.router)
app.include_router(books.router)
