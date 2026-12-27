from fastapi import FastAPI, status
app = FastAPI()
books = ["Sapiens"]
@app.post("/books", status_code=status.HTTP_201_CREATED)
def add_book(title: str):
    books.append(title)
    return {"message": f"Added {title}", "total": len(books)}
@app.delete("/books", status_code=status.HTTP_204_NO_CONTENT)
def delete_all_books():
    books.clear()
@app.get("/books")
def get_books():
    return books
# Run these requests in this order:
# (a) POST /books?title=Hobbit
# (b) GET /books
# (c) DELETE /books
# (d) GET /books