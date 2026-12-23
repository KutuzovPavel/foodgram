# Foodgram - Продуктовый помощник

## Описание
Foodgram — это сервис, который позволяет пользователям публиковать рецепты, подписываться на публикации других авторов, добавлять понравившиеся рецепты в список «Избранное», а также скачивать сводный список продуктов для приготовления выбранных блюд.

## Стек технологий
*   **Backend:** Python 3.9+, Django 6.1.4, Django REST Framework 3.18.3, Djoser, PostgreSQL.
*   **Frontend:** React 17.0.1, react-router-dom, react-scripts.
*   **DevOps:** Docker, Docker Compose, Nginx, Gunicorn.

## Инструкция по запуску (Docker)

1.  Перейдите в папку `infra`:
    ```bash
    cd infra
    ```
2.  Создайте файл `.env` (если его нет) в папке `infra` на основе `.env.example`.
3.  Запустите контейнеры:
    ```bash
    docker-compose up -d --build
    ```
4.  Выполните миграции и соберите статику (если не настроено в Dockerfile):
    ```bash
    docker-compose exec backend python manage.py migrate
    docker-compose exec backend python manage.py collectstatic --noinput
    ```

## Инструкция по запуску (локально)

### Backend
1.  Создайте виртуальное окружение:
    ```bash
    python -m venv venv
    source venv/bin/activate  # для Linux/macOS
    # или
    venv\Scripts\activate     # для Windows
    ```
2.  Установите зависимости:
    ```bash
    pip install -r backend/requirements.txt
    ```
3.  Примените миграции:
    ```bash
    python backend/manage.py migrate
    ```
4.  Запустите сервер:
    ```bash
    python backend/manage.py runserver
    ```

### Frontend
1.  Перейдите в папку `frontend`:
    ```bash
    cd frontend
    ```
2.  Установите зависимости:
    ```bash
    npm install
    ```
3.  Запустите проект:
    ```bash
    npm start
    ```

## Документация API
Спецификация API доступна по адресу: `http://localhost/api/docs/` (при работе в Docker).

## Примеры запросов
Примеры запросов можно найти в папке `postman_collection/`.

## Авторство
Разработчик: Кутузов Павел
Ревьюер: Диляра Фасхутдинова
