# -*- coding: utf-8 -*-
"""Модуль зависимостей API: получение сессии БД."""
from app.db.db import SessionLocal


def get_db():
    """Зависимость FastAPI: отдаёт сессию SQLAlchemy и закрывает её после запроса."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
