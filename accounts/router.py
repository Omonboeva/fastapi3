from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class User(BaseModel):
    username: str
    email: str

users = {}
counter = 1

@router.get("/")
def get_users():
    return {"users": list(users.values())}

@router.get("/{user_id}")
def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")
    return users[user_id]

@router.post("/")
def create_user(user: User):
    global counter
    users[counter] = {"id": counter, "username": user.username, "email": user.email, "active": True}
    counter += 1
    return {"message": "Foydalanuvchi yaratildi", "user": users[counter - 1]}

@router.post("/{user_id}/deactivate")
def deactivate_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")
    users[user_id]["active"] = False
    return {"message": "Foydalanuvchi deaktiv qilindi", "user": users[user_id]}