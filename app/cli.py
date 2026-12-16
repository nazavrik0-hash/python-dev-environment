# -*- coding: utf-8 -*-
"""Консольный вывод данных из базы данных (задание 5)."""
import os
import sys

# Позволяет запускать и как `python app/cli.py`, и как `python -m app.cli`
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db import crud
from app.db.db import get_session


def main():
    session = get_session()
    try:
        categories = crud.get_categories(session)
        print("=== Категории книг ===")
        for category in categories:
            print(f"{category.id}. {category.title}")

        print()
        print("=== Книги ===")
        for category in categories:
            print(f"\n[{category.title}]")
            for book in crud.get_books_by_category(session, category.id):
                print(f"  - {book.title} | {book.price} руб. | {book.description}")
    finally:
        session.close()


if __name__ == "__main__":
    main()
