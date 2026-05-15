from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime


# ── Auth ──────────────────────────────────────────────────────────────────────

class RegisterRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=80)
    email: str = Field(..., min_length=5)
    password: str = Field(..., min_length=6)


class LoginRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    name: str
    email: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    created_at: str


# ── Menu ──────────────────────────────────────────────────────────────────────

class MenuItemResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    price: float
    category: str
    image_url: Optional[str]
    available: int


# ── Orders ────────────────────────────────────────────────────────────────────

class OrderItem(BaseModel):
    id: int
    name: str
    qty: int
    price: float


class CreateOrderRequest(BaseModel):
    items: List[OrderItem]
    total: float = Field(..., gt=0)


class OrderResponse(BaseModel):
    order_id: int
    status: str
    total: float
    message: str = "Order placed successfully"


class OrderHistoryItem(BaseModel):
    id: int
    user_id: int
    items: List[OrderItem]
    total: float
    status: str
    created_at: str
