from fastapi import FastAPI, HTTPException, Query, Path
from datetime import datetime
from pydantic import BaseModel, Field

class Book(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=1, max_length=250)
    author: str = Field(min_length=1, max_length=250)
    category: str = Field(min_length=1, max_length=250)
    price: float = Field(ge=0.0, description="The price of the book must be non-negative.")
    year: int = Field(ge=1440,
        le=datetime.now().year + 1,
        description="The year the book was published.")
    
app = FastAPI()
BOOKS=[
    Book(id=1, title='Things Fall Apart', author='Chinua Achebe', category='Classic Literary Fiction', price=500, year=1958),
    Book(id=2, title='Half of a Yellow Sun', author='Chimamanda Ngozi Adichie', category='Historical Fiction', price=250, year=2006),
    Book(id=3, title='1984', author='George Orwell', category='Dystopian Fiction', price=300, year=1949),
    Book(id=4, title='Atomic Habits', author='James Clear', category='Self-Help/Personal Development', price=100, year=2018),
    Book(id=5, title='Sapiens: A Brief History of Humankind', author='Yuval Noah Harari', category='Nonfiction / History', price=350, year=2011),
    Book(id=6, title='Dune', author='Frank Herbert', category='Science Fiction', price=150, year=1965),
    Book(id=7, title='And Then There Were None', author='Agatha Christie', category='Mystery/Thriller', price=400, year=1939)
]
# Route 1: Returns ALL books when user visits /books
@app.get("/books")
async def read_all_books():
    return BOOKS
    

# Route 2: Searches BOOKS and returns the category
@app.get("/books/category", response_model=list[Book])
async def read_category_by_query(category: str = Query(...)):
    books_to_return = []

    for book in BOOKS:
        if book.category.casefold() == category.casefold():
            books_to_return.append(book)

    if not books_to_return:
        raise HTTPException(
            status_code=404,
            detail=f"No books found in category '{category}'"
        )

    return books_to_return

# Route 3: Searches BOOKS and returns the matching book when user visits /books/1
@app.get("/books/{book_id}", response_model=Book)
async def read_book(book_id: int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail=f"Book with id '{book_id}' not found.")

# Route 4: create a new book
@app.post("/books", response_model=Book, status_code=201)
async def create_book(book: Book):
    for existing_book in BOOKS:
        if existing_book.id == book.id:
            raise HTTPException(status_code=409, detail=f"Book with id '{book.id}' already exists.")
    BOOKS.append(book)
    return book

#Route 5: update a book
@app.put("/books/{book_id}", response_model=Book)
async def update_book(updated_book: Book, book_id: int = Path(gt=0)):
    if updated_book.id != book_id:
        raise HTTPException(
            status_code=400,
            detail="The book ID in the URL must match the ID in the request body."
        )

    for index, existing_book in enumerate(BOOKS):
        if existing_book.id == book_id:
            BOOKS[index] = updated_book
            return updated_book

    raise HTTPException(
        status_code=404,
        detail=f"Book with id '{book_id}' not found."
    )


#route 6: delete a book
@app.delete("/books/{book_id}", status_code=204)
async def delete_book(book_id: int = Path(gt=0)):
    for index, existing_book in enumerate(BOOKS):
        if existing_book.id == book_id:
            BOOKS.pop(index)
            return
    raise HTTPException(status_code=404, detail=f"Book with id '{book_id}' not found.")