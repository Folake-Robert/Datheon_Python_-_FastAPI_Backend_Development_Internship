from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

# --- Author Schemas ---
class AuthorBase(BaseModel):
    name: str = Field(min_length=1, max_length=250)

class AuthorCreate(AuthorBase):
    pass

class AuthorResponse(AuthorBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

# --- Book Schemas ---
class BookBase(BaseModel):
    title: str = Field(min_length=1, max_length=250)
    category: str = Field(min_length=1, max_length=250)
    price: float = Field(ge=0.0)
    year: int = Field(ge=1440, le=datetime.now().year + 1)
    author_id: int = Field(gt=0)

class BookCreate(BookBase):
    pass

class BookResponse(BookBase):
    id: int
    author: AuthorResponse  # Includes nested author details via relational join!
    model_config = ConfigDict(from_attributes=True)
