# python-dev-environment

Учебный проект по настройке рабочей среды для Python-разработки и работе с базой данных PostgreSQL.

## Описание

Проект создан в рамках заданий:
1. «Настройка рабочей среды для Python-разработки» — WSL (Ubuntu), Python 3, Git, GitHub, Visual Studio Code.
2. «Работа с базой данных PostgreSQL в Python» — PostgreSQL, SQLAlchemy, CRUD-модуль.

## Структура проекта

```
.
├── app/
│   ├── __init__.py
│   ├── main.py          # вывод данных из БД
│   ├── init_db.py       # создание таблиц и начальных данных
│   └── db/
│       ├── __init__.py
│       ├── db.py        # подключение к PostgreSQL
│       ├── models.py    # модели таблиц categories и books
│       └── crud.py      # CRUD-функции
├── examples/
│   ├── screenshot.png       # задание 1: запуск программы
│   └── task5_result.png     # задание 2: работа с PostgreSQL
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

## Запуск

```bash
source venv/bin/activate
python app/init_db.py    # создать таблицы и заполнить данными
python app/main.py       # вывести данные из БД
```

## Модели БД

- **categories** — категории книг: `id`, `title`.
- **books** — книги: `id`, `title`, `description`, `price`, `url`, `category_id` (ссылка на `categories.id`).

CRUD-функции для обеих таблиц находятся в `app/db/crud.py`.

## Автор

Назаров Ярослав
