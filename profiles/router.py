from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class Profile(BaseModel):
    user_id: int
    bio: str
    location: str

profiles = {}

@router.get("/")
def get_profiles():
    return {"profiles": list(profiles.values())}

@router.get("/{user_id}")
def get_profile(user_id: int):
    if user_id not in profiles:
        raise HTTPException(status_code=404, detail="Profil topilmadi")
    return profiles[user_id]

@router.post("/")
def create_profile(profile: Profile):
    if profile.user_id in profiles:
        raise HTTPException(status_code=400, detail="Profil allaqachon mavjud")
    profiles[profile.user_id] = {"user_id": profile.user_id, "bio": profile.bio, "location": profile.location}
    return {"message": "Profil yaratildi", "profile": profiles[profile.user_id]}

@router.post("/{user_id}/reset-bio")
def reset_bio(user_id: int):
    if user_id not in profiles:
        raise HTTPException(status_code=404, detail="Profil topilmadi")
    profiles[user_id]["bio"] = ""
    return {"message": "Bio tozalandi", "profile": profiles[user_id]}