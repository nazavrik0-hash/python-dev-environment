# python-dev-environment

Учебный проект по настройке рабочей среды для Python-разработки, работе с базой данных PostgreSQL и созданию API на FastAPI.

## Описание

Проект создан в рамках заданий:
1. «Настройка рабочей среды для Python-разработки» — WSL (Ubuntu), Python 3, Git, GitHub, Visual Studio Code.
2. «Работа с базой данных PostgreSQL в Python» — PostgreSQL, SQLAlchemy, CRUD-модуль.
3. «Работа с API на Python» — FastAPI, Pydantic-схемы, роуты, Swagger-документация.

## Структура проекта

```
.
├── app/
│   ├── __init__.py
│   ├── main.py          # точка входа FastAPI: роутеры, /health, /docs
│   ├── cli.py           # консольный вывод данных из БД (задание 5)
│   ├── init_db.py       # создание таблиц и начальных данных
│   ├── schemas.py       # Pydantic-схемы (что принимаем/возвращаем в API)
│   ├── api/
│   │   ├── __init__.py
│   │   ├── deps.py      # зависимость get_db (сессия SQLAlchemy)
│   │   ├── books.py     # роутер /books
│   │   └── categories.py# роутер /categories
│   └── db/
│       ├── __init__.py
│       ├── db.py        # подключение к PostgreSQL
│       ├── models.py    # модели таблиц categories и books
│       └── crud.py      # CRUD-функции
├── examples/
│   ├── screenshot.png        # задание 4: запуск программы
│   ├── task5_result.png      # задание 5: работа с PostgreSQL
│   ├── task6_swagger.png     # задание 6: Swagger /docs
│   ├── task6_request.png     # задание 6: успешный запрос GET /books/ (200)
│   └── task6_psql.png        # задание 6: SELECT из таблиц в psql
├── .env                 # параметры подключения к БД
├── .gitignore
├── requirements.txt     # зависимости проекта
└── README.md
```

## Установка

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## База данных

PostgreSQL (WSL, Ubuntu). Параметры подключения заданы в файле `.env`:

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=octagon_db
DB_USER=octagon
DB_PASSWORD=12345
```

Пользователь `octagon` и база `octagon_db` создаются в PostgreSQL.

## Запуск API

```bash
source venv/bin/activate
python app/init_db.py                 # создать таблицы и заполнить данными (при необходимости)
uvicorn app.main:app --reload         # запустить API на http://127.0.0.1:8000
```

После запуска:
- http://127.0.0.1:8000/docs — Swagger UI со всеми эндпоинтами;
- http://127.0.0.1:8000/health — проверка, что сервис жив; (`{"status":"ok"}`)
- http://127.0.0.1:8000/books/ — список книг;
- http://127.0.0.1:8000/categories/ — список категорий.

Примеры запросов:

```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/books/
curl "http://127.0.0.1:8000/books/?category_id=1"
curl -X POST http://127.0.0.1:8000/categories/ -H "Content-Type: application/json" -d '{"title":"Новая категория"}'
```

## Эндпоинты

### Категории
| Метод | Путь | Описание |
|---|---|---|
| GET | `/categories/` | список категорий |
| GET | `/categories/{category_id}` | категория по id |
| POST | `/categories/` | создать категорию (201) |
| PUT / PATCH | `/categories/{category_id}` | обновить категорию |
| DELETE | `/categories/{category_id}` | удалить категорию (204) |

### Книги
| Метод | Путь | Описание |
|---|---|---|
| GET | `/books/` | список книг; фильтр `?category_id=` |
| GET | `/books/{book_id}` | книга по id |
| POST | `/books/` | создать книгу (201; проверяется существование категории) |
| PUT / PATCH | `/books/{book_id}` | обновить книгу |
| DELETE | `/books/{book_id}` | удалить книгу (204) |

## Модели БД

- **categories** — категории книг: `id`, `title`.
- **books** — книги: `id`, `title`, `description`, `price`, `url`, `category_id` (ссылка на `categories.id`).

CRUD-функции для обеих таблиц находятся в `app/db/crud.py`.

## Консольный вывод (задание 5)

```bash
source venv/bin/activate
python app/cli.py
```

## Автор

Назаров Ярослав
