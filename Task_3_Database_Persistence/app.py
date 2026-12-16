from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Query, Path, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

import models
import schemas
from database import engine, get_db

# Automatically create SQLite tables on server startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)

# --- Author Endpoints ---
@app.post("/authors", response_model=schemas.AuthorResponse, status_code=201)
async def create_author(author: schemas.AuthorCreate, db: AsyncSession = Depends(get_db)):
    new_author = models.Author(name=author.name)
    db.add(new_author)
    await db.commit()
    await db.refresh(new_author)
    return new_author

@app.get("/authors", response_model=list[schemas.AuthorResponse])
async def read_all_authors(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(models.Author))
    return result.scalars().all()

# --- Book Endpoints (with Relational Joins) ---
@app.get("/books", response_model=list[schemas.BookResponse])
async def read_all_books(db: AsyncSession = Depends(get_db)):
    # selectinload performs the relational join to fetch the linked Author
    result = await db.execute(
        select(models.Book).options(selectinload(models.Book.author))
    )
    return result.scalars().all()

@app.get("/books/category", response_model=list[schemas.BookResponse])
async def read_category_by_query(category: str = Query(...), db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(models.Book)
        .options(selectinload(models.Book.author))
        .where(models.Book.category.ilike(category))
    )
    books = result.scalars().all()
    if not books:
        raise HTTPException(status_code=404, detail=f"No books found in category '{category}'")
    return books

@app.get("/books/{book_id}", response_model=schemas.BookResponse)
async def read_book(book_id: int = Path(gt=0), db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(models.Book)
        .options(selectinload(models.Book.author))
        .where(models.Book.id == book_id)
    )
    book = result.scalar_one_or_none()
    if not book:
        raise HTTPException(status_code=404, detail=f"Book with id '{book_id}' not found.")
    return book

@app.post("/books", response_model=schemas.BookResponse, status_code=201)
async def create_book(book: schemas.BookCreate, db: AsyncSession = Depends(get_db)):
    # Verify the author exists before creating the book
    author_result = await db.execute(select(models.Author).where(models.Author.id == book.author_id))
    if not author_result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail=f"Author with id '{book.author_id}' not found.")

    new_book = models.Book(**book.model_dump())
    db.add(new_book)
    await db.commit()

    # Re-fetch with selectinload so the nested author object is populated in the response
    result = await db.execute(
        select(models.Book)
        .options(selectinload(models.Book.author))
        .where(models.Book.id == new_book.id)
    )
    return result.scalar_one()

@app.put("/books/{book_id}", response_model=schemas.BookResponse)
async def update_book(updated_book: schemas.BookCreate, book_id: int = Path(gt=0), db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(models.Book)
        .options(selectinload(models.Book.author))
        .where(models.Book.id == book_id)
    )
    existing_book = result.scalar_one_or_none()
    if not existing_book:
        raise HTTPException(status_code=404, detail=f"Book with id '{book_id}' not found.")

    for key, value in updated_book.model_dump().items():
        setattr(existing_book, key, value)

    await db.commit()
    await db.refresh(existing_book)
    return existing_book

@app.delete("/books/{book_id}", status_code=204)
async def delete_book(book_id: int = Path(gt=0), db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(models.Book).where(models.Book.id == book_id))
    existing_book = result.scalar_one_or_none()
    if not existing_book:
        raise HTTPException(status_code=404, detail=f"Book with id '{book_id}' not found.")

    await db.delete(existing_book)
    await db.commit()
