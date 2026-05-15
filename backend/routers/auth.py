from fastapi import APIRouter, HTTPException, Depends
import sqlite3
from db.database import get_db
from models.user import UserModel
from schemas.schemas import RegisterRequest, LoginRequest, TokenResponse, UserResponse
from core.security import hash_password, verify_password, create_access_token, get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=TokenResponse, status_code=201)
def register(body: RegisterRequest, db: sqlite3.Connection = Depends(get_db)):
    user_model = UserModel(db)

    if user_model.email_exists(body.email):
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed = hash_password(body.password)
    user_id = user_model.create(body.name, body.email, hashed)
    token = create_access_token(user_id, body.email)

    return TokenResponse(
        access_token=token,
        name=body.name,
        email=body.email,
    )


@router.post("/login", response_model=TokenResponse)
def login(body: LoginRequest, db: sqlite3.Connection = Depends(get_db)):
    user_model = UserModel(db)
    user = user_model.find_by_email(body.email)

    if not user or not verify_password(body.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    token = create_access_token(user["id"], user["email"])

    return TokenResponse(
        access_token=token,
        name=user["name"],
        email=user["email"],
    )


@router.get("/me", response_model=UserResponse)
def get_me(
    current_user: dict = Depends(get_current_user),
    db: sqlite3.Connection = Depends(get_db),
):
    user_model = UserModel(db)
    user = user_model.find_by_id(current_user["user_id"])

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return UserResponse(**user)
