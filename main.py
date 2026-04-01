from fastapi import FastAPI
from accounts.router import router as accounts_router
from profiles.router import router as profiles_router

app = FastAPI(title="Users API")

app.include_router(accounts_router, prefix="/accounts", tags=["Accounts"])
app.include_router(profiles_router, prefix="/profiles", tags=["Profiles"])

@app.get("/")
def root():
    return {"message": "Users API ishlayapti"}