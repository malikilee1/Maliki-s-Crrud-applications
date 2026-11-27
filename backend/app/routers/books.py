"""CRRUD endpoints for the Book model."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.database import get_session
from app.models import Book, BookCreate, BookRead, BookUpdate

router = APIRouter(prefix="/books", tags=["books"])


def _get_or_404(session: Session, book_id: int) -> Book:
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


# Create
@router.post("/", response_model=BookRead, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, session: Session = Depends(get_session)):
    db_book = Book.model_validate(book)
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book


# Read All
@router.get("/", response_model=list[BookRead])
def read_books(session: Session = Depends(get_session)):
    return session.exec(select(Book)).all()


# Read One
@router.get("/{book_id}", response_model=BookRead)
def read_book(book_id: int, session: Session = Depends(get_session)):
    return _get_or_404(session, book_id)


# Update
@router.patch("/{book_id}", response_model=BookRead)
def update_book(book_id: int, book: BookUpdate, session: Session = Depends(get_session)):
    db_book = _get_or_404(session, book_id)
    db_book.sqlmodel_update(book.model_dump(exclude_unset=True))
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book


# Delete
@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, session: Session = Depends(get_session)):
    db_book = _get_or_404(session, book_id)
    session.delete(db_book)
    session.commit()
