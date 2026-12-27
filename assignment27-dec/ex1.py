from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{me}")
def get_user(me: str):
    return {"user": me}

@app.get("/users/{username}")
def get_username():
    return {"user": "the logged-in user"}
