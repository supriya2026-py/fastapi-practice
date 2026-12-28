# Question 7 --- 500 error after adding a book
from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class Book(BaseModel):
    title: str
    price: float
@app.post("/books")
def add_book(book : Book):
    return book
# POST /books with {"title": "Sapiens", "price": 499} should return the book that was sent