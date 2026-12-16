# -*- coding: utf-8 -*-
"""CRUD-функции для таблиц categories и books."""
from .models import Book, Category


# ------------------------------------------------------------------ categories
def create_category(session, title):
    category = Category(title=title)
    session.add(category)
    session.commit()
    session.refresh(category)
    return category


def get_category(session, category_id):
    return session.get(Category, category_id)


def get_categories(session):
    return session.query(Category).order_by(Category.id).all()


def update_category(session, category_id, title):
    category = session.get(Category, category_id)
    if category is None:
        return None
    category.title = title
    session.commit()
    session.refresh(category)
    return category


def delete_category(session, category_id):
    category = session.get(Category, category_id)
    if category is None:
        return False
    session.delete(category)
    session.commit()
    return True


# ------------------------------------------------------------------ books
def create_book(session, title, description, price, category_id, url=None):
    book = Book(
        title=title,
        description=description,
        price=price,
        category_id=category_id,
        url=url,
    )
    session.add(book)
    session.commit()
    session.refresh(book)
    return book


def get_book(session, book_id):
    return session.get(Book, book_id)


def get_books(session):
    return session.query(Book).order_by(Book.id).all()


def get_books_by_category(session, category_id):
    return session.query(Book).filter(Book.category_id == category_id).order_by(Book.id).all()


def update_book(session, book_id, **fields):
    book = session.get(Book, book_id)
    if book is None:
        return None
    for name, value in fields.items():
        if hasattr(book, name):
            setattr(book, name, value)
    session.commit()
    session.refresh(book)
    return book


def delete_book(session, book_id):
    book = session.get(Book, book_id)
    if book is None:
        return False
    session.delete(book)
    session.commit()
    return True
