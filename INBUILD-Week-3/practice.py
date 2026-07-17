from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

member = None

class User(BaseModel):
    username: str
    password: str


@app.get("/")
def home():
    return {"message": "회원 관리 API입니다."}


@app.post("/signup")
def signup(user: User):
    global member
    member = user

    return {
        "message": "회원가입이 완료되었습니다.",
        "username": user.username
    }


@app.post("/login")
def login(user: User):
    if member is None:
        return {"message": "회원가입을 먼저 해주세요."}

    if user.username == member.username and user.password == member.password:
        return {"message": "로그인 성공!"}

    return {"message": "로그인 실패!"}


@app.get("/user")
def get_user():
    if member is None:
        return {"message": "등록된 회원이 없습니다."}

    return {
        "username": member.username
    }


@app.get("/hello")
def hello(name: str):
    return {
        "message": f"안녕하세요, {name}님!"
    }