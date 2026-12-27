from fastapi import FastAPI

app = FastAPI()


books = ["Wings of Fire", "The Alchemist"]

@app.post("/books")
def post_books():
    return books