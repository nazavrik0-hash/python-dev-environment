# -*- coding: utf-8 -*-
"""Инициализация базы данных: создание таблиц и начальных данных."""
import os
import sys

# Позволяет запускать модуль и как `python app/init_db.py`, и как `python -m app.init_db`
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db import crud
from app.db.db import engine, get_session
from app.db.models import Base

# Категории и книги для наполнения базы
DATA = {
    "Фантастика": [
        {
            "title": "Дюна",
            "description": "Фрэнк Герберт. История планеты Арракис и дома Атрейдесов.",
            "price": 890,
        },
        {
            "title": "451 градус по Фаренгейту",
            "description": "Рэй Брэдбери. Роман о мире, где книги подлежат сожжению.",
            "price": 540,
        },
        {
            "title": "Солярис",
            "description": "Станислав Лем. Разумный океан планеты Солярис.",
            "price": 610,
        },
    ],
    "Классика": [
        {
            "title": "Война и мир",
            "description": "Лев Толстой. Роман-эпопея о русском обществе эпохи войн.",
            "price": 1200,
        },
        {
            "title": "Мастер и Маргарита",
            "description": "Михаил Булгаков. Роман о добре и зле, любви и творчестве.",
            "price": 720,
        },
    ],
    "Программирование": [
        {
            "title": "Python. К вершинам мастерства",
            "description": "Лусиано Рамальо. Продвинутые приёмы программирования на Python.",
            "price": 1850,
        },
        {
            "title": "Чистый код",
            "description": "Роберт Мартин. Практика написания поддерживаемого кода.",
            "price": 1480,
        },
        {
            "title": "PostgreSQL. Первое знакомство",
            "description": "Введение в реляционные базы данных и PostgreSQL.",
            "price": 990,
        },
    ],
}


def init_db():
    """Создаёт таблицы и заполняет их категориями и книгами."""
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    session = get_session()
    try:
        for category_title, books in DATA.items():
            category = crud.create_category(session, category_title)
            for book in books:
                crud.create_book(
                    session,
                    title=book["title"],
                    description=book["description"],
                    price=book["price"],
                    category_id=category.id,
                )
    finally:
        session.close()

    print("База данных инициализирована.")
    print(f"Создано категорий: {len(DATA)}")
    print(f"Создано книг: {sum(len(v) for v in DATA.values())}")


if __name__ == "__main__":
    init_db()
