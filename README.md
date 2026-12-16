# Datheon Python + FastAPI Backend Development Internship

This repository contains my completed backend engineering tasks built with Python, FastAPI, Pydantic, and async SQLAlchemy.

## Repository Structure
- **`Task_1_Bookstore_API/`**: RESTful Bookstore API using Pydantic validation, custom constraints, query filtering, and in-memory storage (`main.py`).
- **`Task_3_Database_Persistence/`**: Persistent Bookstore API using async SQLAlchemy, SQLite (`aiosqlite`), and a one-to-many relational model between `Author` and `Book` (`app.py`, `database.py`, `models.py`, `schemas.py`).

## Key Features & Endpoints

### Task 1: In-Memory Bookstore API
- `GET /books` — Retrieve all books
- `GET /books/category?category=...` — Filter books by category (case-insensitive)
- `GET /books/{book_id}` — Retrieve a single book by ID
- `POST /books` — Create a new book with duplicate ID conflict checks (`409`)
- `PUT /books/{book_id}` — Update an existing book
- `DELETE /books/{book_id}` — Remove a book (`204 No Content`)

### Task 3: Database-Backed Bookstore API
- `POST /authors` & `GET /authors` — Create and list authors in SQLite
- Full CRUD `/books` endpoints with relational joins (`selectinload`) that automatically return nested author details and persist across server restarts

## Setup & How to Run

1. **Install required packages:**
   ```bash
   pip install fastapi uvicorn sqlalchemy aiosqlite greenlet
   ```

2. **Run Task 1 (In-Memory Bookstore API):**
   ```bash
   cd Task_1_Bookstore_API
   uvicorn main:app --reload
   ```

3. **Run Task 3 (Database-Backed Bookstore API):**
   ```bash
   cd Task_3_Database_Persistence
   uvicorn app:app --reload
   ```

4. **Test the Endpoints:**
   Open your browser to `http://127.0.0.1:8000/docs` to interact with the Swagger UI documentation.
