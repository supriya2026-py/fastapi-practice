# from fastapi import FastAPI

# app = FastAPI()
# @app.get("/books/popular")
# def get_popular_books():
#     return ["Sapiens", "The Hobbit"]
# @app.get("/books/{title}")
# def get_book_by_title(title: str):
#     return {"searching_for": title}
# # GET /books/popular should return the list of popular books.


# Question 2 --- Path parameter name does not match
from fastapi import FastAPI

app = FastAPI()

books = {1: "Sapiens", 2: "The Hobbit"}


@app.get("/books/{book_id}")
def get_book(book_id: int):
    return {"id": book_id, "title": books[book_id]}

# GET /books/1 should return {"id": 1, "title": "Sapiens"}.