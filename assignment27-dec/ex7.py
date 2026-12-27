# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()


# class Book(BaseModel):
#     title: str
#     subtitle: str | None
#     pages: int | None = None
#     language: str = "English"


# @app.post("/books")
# def add_book(book: Book):
#     return book
# Requests (JSON body):

# (a) POST /books with {"title": "Sapiens", "subtitle": null}
# (b) POST /books with {"title": "Sapiens"}
# (c) POST /books with {"title": "Sapiens", "subtitle": "A Brief History", "pages": "443", "language": "Hindi"}


from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Book(BaseModel):
    title: str
    subtitle: str | None
    pages: int | None = None
    language: str = "English"


@app.post("/books")
def add_book(book: Book):
    return book