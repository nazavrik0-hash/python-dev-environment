# -*- coding: utf-8 -*-
"""Pydantic-схемы для валидации запросов и ответов API."""
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


# ------------------------------------------------------------------ categories
class CategoryBase(BaseModel):
    """Базовая схема категории."""
    title: str = Field(..., min_length=1, max_length=100, description="Название категории")


class CategoryCreate(CategoryBase):
    """Схема создания категории."""
    pass


class CategoryUpdate(CategoryBase):
    """Схема обновления категории."""
    pass


class CategoryOut(CategoryBase):
    """Схема ответа с категорией."""
    id: int

    model_config = ConfigDict(from_attributes=True)


# ------------------------------------------------------------------ books
class BookBase(BaseModel):
    """Базовая схема книги."""
    title: str = Field(..., min_length=1, max_length=200, description="Название книги")
    description: Optional[str] = Field(None, description="Описание книги")
    price: float = Field(0, ge=0, description="Цена книги")
    url: Optional[str] = Field(None, max_length=500, description="Ссылка на товар")
    category_id: int = Field(..., description="ID категории")


class BookCreate(BookBase):
    """Схема создания книги."""
    pass


class BookUpdate(BaseModel):
    """Схема обновления книги (все поля необязательны)."""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    price: Optional[float] = Field(None, ge=0)
    url: Optional[str] = Field(None, max_length=500)
    category_id: Optional[int] = None


class BookOut(BookBase):
    """Схема ответа с книгой."""
    id: int

    model_config = ConfigDict(from_attributes=True)
