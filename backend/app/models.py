"""Data model and Pydantic/SQLModel schemas for validation."""

from sqlmodel import Field, SQLModel


class BookBase(SQLModel):
    """Fields shared by every Book schema."""

    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=100)
    year: int = Field(ge=0, le=2100)
    genre: str = Field(default="General", max_length=50)
    rating: float | None = Field(default=None, ge=0, le=5)


class Book(BookBase, table=True):
    """The database table."""

    id: int | None = Field(default=None, primary_key=True)


class BookCreate(BookBase):
    """Body for POST /books."""


class BookRead(BookBase):
    """What the API sends back."""

    id: int


class BookUpdate(SQLModel):
    """Body for PATCH /books/{id}. Every field is optional."""

    title: str | None = Field(default=None, min_length=1, max_length=200)
    author: str | None = Field(default=None, min_length=1, max_length=100)
    year: int | None = Field(default=None, ge=0, le=2100)
    genre: str | None = Field(default=None, max_length=50)
    rating: float | None = Field(default=None, ge=0, le=5)
