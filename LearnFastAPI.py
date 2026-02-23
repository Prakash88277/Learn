from fastapi import FastAPI
from pydantic import BaseModel, Field
import uvicorn

app = FastAPI()

Books = []
class Book(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    author: str = Field(..., min_length=3, max_length=100)
    pages: int = Field(..., gt=50)

@app.get("/Books")
def get_books(limit: int | None = None):
    if limit:
        return {"Books": Books[:limit]}
    return {"Books": Books}

@app.get("/Books/{book_id}")
def get_book(book_id: int):
    for book in Books:
        if(book['id'] == book_id):
            return book
    return {"error": "Book Does not exsist."}

@app.post("/books")
def set_book(book: Book):
    new_book = {
        "id": len(Books)+1,
        "title": book.title,
        "author": book.author,
        "pages": book.pages
    }
    Books.append(new_book)
    return new_book

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)