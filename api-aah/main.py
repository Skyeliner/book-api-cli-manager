from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from database import SessionLocal, engine
import models

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Book API")

class BookSchema(BaseModel):
    title: str
    author: str
    status: Optional[str] = "to-read"  # to-read, reading, done
    rating: Optional[int] = None

@app.post("/books/")
def add_book(book: BookSchema):
    db = SessionLocal()
    new_book = models.Book(
        title=book.title,
        author=book.author,
        status=book.status,
        rating=book.rating
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    db.close()
    return {"message": "Book added!", "book": book.dict()}

@app.get("/books/", response_model=List[BookSchema])
def list_books(status: Optional[str] = None):
    db = SessionLocal()
    query = db.query(models.Book)
    if status:
        query = query.filter(models.Book.status == status)
    books = query.all()
    db.close()
    return books

@app.patch("/books/{book_id}")
def update_book(book_id: int, status: Optional[str] = None, rating: Optional[int] = None):
    db = SessionLocal()
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not book:
        db.close()
        raise HTTPException(status_code=404, detail="Book not found")
    if status:
        book.status = status
    if rating is not None:
        book.rating = rating
    db.commit()
    db.refresh(book)
    db.close()
    return {"message": "Book updated!"}

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    db = SessionLocal()
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not book:
        db.close()
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(book)
    db.commit()
    db.close()
    return {"message": "Book deleted!"}
