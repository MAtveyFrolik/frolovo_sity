# Портал Администрации города Фролово

Полноценное fullstack веб-приложение для Администрации города Фролово. Включает публичный информационный портал и закрытый личный кабинет для подачи обращений граждан.

## Технологии

*   **Backend**: Python 3, Django, Django REST Framework, JWT (SimpleJWT), PostgreSQL (в dev-режиме SQLite).
*   **Frontend**: Node.js, Vue 3 (Composition API), Vite, Vue Router, Pinia, Axios.
*   **Дизайн**: Оригинальная HTML/CSS верстка (`style.css`), полностью адаптированная под компонентный подход Vue.

## Запуск проекта (Development)

### 1. Бэкенд (Django)

```bash
cd backend
python -m venv venv
.\venv\Scripts\activate  # (Windows)
pip install -r requirements.txt

# Создание БД и применение миграций
python manage.py migrate

# (Опционально) Заполнение базы тестовыми данными (категории, пользователи, обращения)
python manage.py seed_data

# Запуск сервера
python manage.py runserver
```
Бэкенд будет доступен по адресу: `http://localhost:8000`

### 2. Фронтенд (Vue 3)

```bash
cd frontend
npm install
npm run dev
```
Фронтенд будет доступен по адресу: `http://localhost:5173`

## Тестовые пользователи (если применен seed_data)
*   **Администратор**: `admin@frolovo.ru` / `admin123`
*   **Модератор**: `moderator@frolovo.ru` / `moderator123`
*   **Гражданин**: `citizen@frolovo.ru` / `citizen123`
