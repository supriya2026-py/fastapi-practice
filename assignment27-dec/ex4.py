# from fastapi import FastAPI

# app = FastAPI()

# books = [
#     {"title": "Wings of Fire", "genre": "Biography"},
#     {"title": "The Alchemist", "genre": "Fiction"},
#     {"title": "Sapiens", "genre": "History"},
#     {"title": "The Hobbit", "genre": "Fiction"},
# ]


# @app.get("/books")
# def list_books(genre: str | None = None, limit: int = 2):
#     result = books
#     if genre:
#         result = [b for b in books if b["genre"].lower() == genre.lower()]
#     return result[:limit]

# Requests:

# (a) GET /books
# (b) GET /books?genre=fiction
# (c) GET /books?genre=FICTION&limit=1
# (d) GET /books?genre=FICTION&limit=1

from fastapi import FastAPI
app = FastAPI()
books = [
    {"title": "Wings of Fire", "genre": "Biography"},
    {"title": "The Alchemist", "genre": "Fiction"},
    {"title": "Sapiens", "genre": "History"},
    {"title": "The Hobbit", "genre": "Fiction"},
]
@app.get("/books")
def list_books(genre: str | None = None, limit: int = 2):
    result = books
    if genre:
        result = [b for b in books if b["genre"].lower() == genre.lower()]
    return result[:limit]