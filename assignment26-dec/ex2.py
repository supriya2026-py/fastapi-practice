# Question 9 --- "Not found" with a success code
from fastapi import FastAPI, HTTPException
app = FastAPI()
books = {1: "Sapiens"}
@app.get("/books/{book_id}")
def get_book(book_id: int):
    if book_id not in books:
        return HTTPException(status_code=404, detail="Book not found")
    return {"id": book_id, "title": books[book_id]}

# check The front end checks the status code to decide whether to show an error. Fix the route so that GET /books/5 tells the client 
# clearly that the book does not exist.