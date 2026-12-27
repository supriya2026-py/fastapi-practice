from fastapi import FastAPI

app = FastAPI()
@app.get("/books/popular")
def get_popular_books():
    return ["Sapiens", "The Hobbit"]
@app.get("/books/{title}")
def get_book_by_title(title: str):
    return {"searching_for": title}
# GET /books/popular should return the list of popular books.