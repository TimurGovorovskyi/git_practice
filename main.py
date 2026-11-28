from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class UserCreate(BaseModel):
    username: str
    email: str

class User(UserCreate):
    id: int

users: list[User] = [
    User(id=1, username="alex", email="alex@example.com"),
    User(id=2, username="maria", email="maria@example.com"),
]

@app.get("/users", response_model=list[User])
def get_users():
    return users

@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    for user in users:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="Користувача не знайдено")

@app.post("/create_user", response_model=User)
def create_user(user_data: UserCreate):
    new_id = users[-1].id + 1 if users else 1
    new_user = User(id=new_id, username=user_data.username, email=user_data.email)
    users.append(new_user)
    return new_user
