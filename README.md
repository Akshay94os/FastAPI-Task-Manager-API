# ✅ FastAPI Task Manager API

A portfolio-ready task management REST API built with FastAPI and PostgreSQL.

## Features
- JWT authentication
- User registration/login
- Task CRUD
- Priority management
- Pending / in-progress / completed workflow
- Due dates
- Today's tasks
- Category filtering
- Dashboard statistics
- Overdue task detection
- PostgreSQL + SQLAlchemy
- Swagger/OpenAPI
- Docker + Docker Compose
- Pytest

## Run

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a PostgreSQL database named `taskmanager`, copy `.env.example` to `.env`, then:

```bash
uvicorn app.main:app --reload
```

Swagger: http://127.0.0.1:8000/docs

## Docker

```bash
docker compose up --build
```

## Main Endpoints

- POST `/auth/register`
- POST `/auth/login`
- POST `/tasks/`
- GET `/tasks/`
- GET `/tasks/today`
- GET `/tasks/{id}`
- PUT `/tasks/{id}`
- PATCH `/tasks/{id}/complete`
- DELETE `/tasks/{id}`
- GET `/dashboard/summary`
- GET `/dashboard/categories`

## GitHub

Repository name:

`fastapi-task-manager-api`

Description:

`Task management REST API built with FastAPI, PostgreSQL, JWT authentication and SQLAlchemy.`

## Author

Akshay Borase
