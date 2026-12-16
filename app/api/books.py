# -*- coding: utf-8 -*-
"""Роутер для работы с книгами."""
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.db import crud
from app.schemas import BookCreate, BookOut, BookUpdate

router = APIRouter(prefix="/books", tags=["books"])


@router.get("/", response_model=list[BookOut], summary="Список книг")
def get_books(
    category_id: Optional[int] = Query(None, description="Фильтр по ID категории"),
    db: Session = Depends(get_db),
):
    if category_id is not None:
        return crud.get_books_by_category(db, category_id)
    return crud.get_books(db)


@router.get("/{book_id}", response_model=BookOut, summary="Книга по id")
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена")
    return book


@router.post("/", response_model=BookOut, status_code=status.HTTP_201_CREATED,
             summary="Создать книгу")
def create_book(payload: BookCreate, db: Session = Depends(get_db)):
    if crud.get_category(db, payload.category_id) is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Категория с таким ID не найдена")
    return crud.create_book(
        db,
        title=payload.title,
        description=payload.description,
        price=payload.price,
        category_id=payload.category_id,
        url=payload.url,
    )


@router.put("/{book_id}", response_model=BookOut, summary="Обновить книгу")
@router.patch("/{book_id}", response_model=BookOut, summary="Обновить книгу (частично)")
def update_book(book_id: int, payload: BookUpdate, db: Session = Depends(get_db)):
    if crud.get_book(db, book_id) is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена")

    fields = payload.model_dump(exclude_unset=True)
    if "category_id" in fields and crud.get_category(db, fields["category_id"]) is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Категория с таким ID не найдена")

    return crud.update_book(db, book_id, **fields)


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Удалить книгу")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    if not crud.delete_book(db, book_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена")
