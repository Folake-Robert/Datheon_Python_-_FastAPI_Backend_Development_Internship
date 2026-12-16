from sqlalchemy import ForeignKey, String, Float, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

class Author(Base):
    __tablename__ = "authors"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(250), unique=True, index=True)

    # One-to-Many relationship: One author can have many books
    books: Mapped[list["Book"]] = relationship(
        back_populates="author", cascade="all, delete-orphan"
    )

class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(250), index=True)
    category: Mapped[str] = mapped_column(String(250))
    price: Mapped[float] = mapped_column(Float)
    year: Mapped[int] = mapped_column(Integer)

    # Foreign key linking to the authors table
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"))

    # Relationship back to the Author model
    author: Mapped["Author"] = relationship(back_populates="books")
