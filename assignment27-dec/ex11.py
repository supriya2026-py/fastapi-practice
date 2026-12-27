from fastapi import FastAPI, HTTPException, status
app = FastAPI()
books = {1: "Sapiens", 2: "The Hobbit"}
@app.get("/books/{book_id}")
def get_book(book_id: int):
    if book_id not in books:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book {book_id} not found",
        )
    return {"id": book_id, "title": books[book_id]}
@app.get("/unsafe/{book_id}")
def get_book_unsafe(book_id: int):
    return {"id": book_id, "title": books[book_id]}

# Requests:

# (a) GET /books/1
# (b) GET /books/9
# (c) GET /unsafe/9 – what status code, and what error appears in the Uvicorn terminal?