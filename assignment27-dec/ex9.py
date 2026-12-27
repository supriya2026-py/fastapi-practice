from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
app = FastAPI()
class MemberIn(BaseModel):
    name: str
    email: EmailStr
    phone: str
class MemberOut(BaseModel):
    id: int
    name: str
    email: EmailStr
@app.post("/members", response_model=MemberOut)
def add_member(member: MemberIn):
    return {"id": 1, **member.model_dump()}

# Requests (JSON body):

# (a) POST /members with {"name": "Asha", "email": "asha@Gmail.COM", "phone": "9876543210"}
# (b) POST /members with {"name": "Asha", "email": "asha.gmail.com", "phone": "9876543210"}