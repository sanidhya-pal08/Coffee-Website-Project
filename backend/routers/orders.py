from fastapi import APIRouter, HTTPException, Depends
from typing import List
import sqlite3
from db.database import get_db
from models.order import OrderModel
from schemas.schemas import CreateOrderRequest, OrderResponse, OrderHistoryItem
from core.security import get_current_user

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("", response_model=OrderResponse, status_code=201)
def create_order(
    body: CreateOrderRequest,
    current_user: dict = Depends(get_current_user),
    db: sqlite3.Connection = Depends(get_db),
):
    items_data = [item.model_dump() for item in body.items]
    order_id = OrderModel(db).create(
        user_id=current_user["user_id"],
        items=items_data,
        total=body.total,
    )
    return OrderResponse(order_id=order_id, status="pending", total=body.total)


@router.get("", response_model=List[OrderHistoryItem])
def get_my_orders(
    current_user: dict = Depends(get_current_user),
    db: sqlite3.Connection = Depends(get_db),
):
    return OrderModel(db).get_by_user(current_user["user_id"])


@router.get("/{order_id}", response_model=OrderHistoryItem)
def get_order(
    order_id: int,
    current_user: dict = Depends(get_current_user),
    db: sqlite3.Connection = Depends(get_db),
):
    order = OrderModel(db).get_by_id(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if order["user_id"] != current_user["user_id"]:
        raise HTTPException(status_code=403, detail="Access denied")
    return order
