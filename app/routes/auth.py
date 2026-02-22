from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from app.core.security import create_token

router = APIRouter(prefix="/api/auth")
print("ESTE AUTH SE ESTA CARGANDO")

# Simulación base de datos en memoria
fake_users_db = {}

class AuthData(BaseModel):
    email: EmailStr
    password: str


@router.post("/register")
def register(data: AuthData):

    if data.email in fake_users_db:
        raise HTTPException(status_code=400, detail="User already exists")

    role = "OWNER" if "owner" in data.email else "WAREHOUSE"

    fake_users_db[data.email] = {
        "email": data.email,
        "password": data.password,
        "role": role
    }

    return {"message": "User created successfully"}


@router.post("/login")
def login(data: AuthData):

    user = fake_users_db.get(data.email)

    if not user or user["password"] != data.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token({
        "sub": user["email"],
        "role": user["role"]
    })

    return {
        "access_token": token,
        "role": user["role"]
    }