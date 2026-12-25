from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class BookIn(BaseModel):            # what the client must send
    title: str
    author: str

class BookPatch(BaseModel):         # every field optional
    title: str | None = None
    author: str | None = None

books = {1: {"id": 1, "title": "Dune", "author": "Frank Herbert"}}
next_id = 2

@app.get("/books")                  # list, with a filter
def list_books(author: str | None = None, limit: int = 10):
    items = list(books.values())
    if author:
        items = [b for b in items if b["author"] == author]
    return items[:limit]

@app.get("/books/{book_id}")        # one book
def get_book(book_id: int):
    if book_id not in books:
        raise HTTPException(404, "Book not found")
    return books[book_id]

@app.post("/books", status_code=201)
def create_book(book: BookIn):
    global next_id
    new = {"id": next_id, **book.model_dump()}
    books[next_id] = new
    next_id += 1
    return new

@app.put("/books/{book_id}")        # replace everything
def replace_book(book_id: int, book: BookIn):
    if book_id not in books:
        raise HTTPException(404, "Book not found")
    books[book_id] = {"id": book_id, **book.model_dump()}
    return books[book_id]

@app.patch("/books/{book_id}")      # change only what was sent
def edit_book(book_id: int, changes: BookPatch):
    if book_id not in books:
        raise HTTPException(404, "Book not found")
    books[book_id].update(changes.model_dump(exclude_unset=True))
    return books[book_id]

@app.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int):
    if books.pop(book_id, None) is None:
        raise HTTPException(404, "Book not found")