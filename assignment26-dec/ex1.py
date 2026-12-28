# Question 8 --- The optional field is not optional
from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class Book(BaseModel):
    title: str
    subtitle: str | None = None
@app.post("/books")
def add_book(book : Book):
    return book
# The client should be able to send just {"title": "Sapiens"} and get subtitle back as null.