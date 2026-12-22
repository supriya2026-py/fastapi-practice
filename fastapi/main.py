from fastapi import FastAPI
app = FastAPI()

@app.get("/students/{id}")
def get_student(id: int):
    return {"id": id, "name": "Priya"}