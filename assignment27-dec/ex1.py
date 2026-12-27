from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{username}")
def get_user(username: str):
    return {"user": username}

@app.get("/users/me")
def get_me():
    return {"user": "the logged-in user"}
