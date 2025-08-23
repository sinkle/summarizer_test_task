# Project Setup Guide

This project is a FastAPI application with Tortoise ORM, Aerich for migrations, and testing setup using pytest.
It uses Docker and Docker Compose for local development.

---

## 🚀 Getting Started

### 1. Clone the Repository

### 2. Build and Start with Docker Compose

```bash
docker-compose up --build
```

This will start the FastAPI app, database, and other dependencies.

---

## 📦 Database Migrations with Aerich

We use **Aerich** to manage database migrations.

### Initialize Aerich (first time only)

```bash
docker-compose run --rm app aerich init -t src.settings.TORTOISE_ORM
```

### Create a New Migration

```bash
docker-compose run --rm app aerich migrate --name add_new_table
```

### Apply Migrations

```bash
docker-compose run --rm app aerich upgrade
```

---

## ✅ Code Quality

We use:

- **ruff** → for linting and formatting checks
- **black** → for code formatting
- **mypy** → for static type checking
- **pre-commit** → to run checks before committing

### Run Linters Locally

```bash
ruff check .
black .
mypy .
```

### Install Pre-commit Hooks

```bash
pre-commit install
```

Now all checks will run automatically before you commit.

---

## 🧪 Running Tests

We use **pytest** and **httpx** for async test client.

### Run Tests with Docker

```bash
docker-compose run --rm app pytest
```

### Run Tests Locally

```bash
pytest
```

---

## ⚡ Useful Commands

- Stop containers:
  ```bash
  docker-compose down
  ```
- Rebuild images:
  ```bash
  docker-compose up --build
  ```
- Run inside container shell:
  ```bash
  docker-compose run --rm app bash
  ```
