# -*- coding: utf-8 -*-
"""Роутер для работы с категориями."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.db import crud
from app.db.models import Category
from app.schemas import CategoryCreate, CategoryOut, CategoryUpdate

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("/", response_model=list[CategoryOut], summary="Список категорий")
def get_categories(db: Session = Depends(get_db)):
    return crud.get_categories(db)


@router.get("/{category_id}", response_model=CategoryOut, summary="Категория по id")
def get_category(category_id: int, db: Session = Depends(get_db)):
    category = crud.get_category(db, category_id)
    if category is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Категория не найдена")
    return category


@router.post("/", response_model=CategoryOut, status_code=status.HTTP_201_CREATED,
             summary="Создать категорию")
def create_category(payload: CategoryCreate, db: Session = Depends(get_db)):
    existing = db.query(Category).filter(Category.title == payload.title).first()
    if existing is not None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Категория с таким названием уже существует")
    return crud.create_category(db, payload.title)


@router.put("/{category_id}", response_model=CategoryOut, summary="Обновить категорию")
@router.patch("/{category_id}", response_model=CategoryOut, summary="Обновить категорию (частично)")
def update_category(category_id: int, payload: CategoryUpdate, db: Session = Depends(get_db)):
    category = crud.update_category(db, category_id, payload.title)
    if category is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Категория не найдена")
    return category


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Удалить категорию")
def delete_category(category_id: int, db: Session = Depends(get_db)):
    if not crud.delete_category(db, category_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Категория не найдена")
