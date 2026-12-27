# from fastapi import FastAPI

# app = FastAPI()

# books = [{"id": 1, "title": "Sapiens"}, {"id": 2, "title": "The Hobbit"}]


# @app.get("/books/{book_id}")
# def get_book(book_id: int):
#     for book in books:
#         if book["id"] == book_id:
#             return book
#     return {"error": "Book not found"}
# Requests:

# (a) GET /books/2
# (b) GET /books/5 – also say whether the status code is correct, and what it should be.



from fastapi import FastAPI

app = FastAPI()

books = [{"id": 1, "title": "Sapiens"}, {"id": 2, "title": "The Hobbit"}]


@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    return {"error": "Book not found"}