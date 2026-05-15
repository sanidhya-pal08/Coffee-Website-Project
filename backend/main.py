import sqlite3
import json
import os
import jwt
import bcrypt
from datetime import datetime, timedelta
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from typing import Optional, List

# ── Config ────────────────────────────────────────────────────────────────────

JWT_SECRET    = os.getenv("JWT_SECRET", "brewed-haven-secret-2024")
JWT_ALGORITHM = "HS256"
JWT_EXPIRE_MINUTES = 60 * 24
DB_PATH       = os.getenv("DB_PATH", "cafe.db")
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")

# ── App ───────────────────────────────────────────────────────────────────────

app = FastAPI(title="Brewed Haven Cafe API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
security = HTTPBearer()

# ── Database ──────────────────────────────────────────────────────────────────

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    try:
        yield conn
    finally:
        conn.close()

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    name          TEXT    NOT NULL,
    email         TEXT    UNIQUE NOT NULL,
    password_hash TEXT    NOT NULL,
    created_at    TEXT    DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS menu_items (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT    NOT NULL,
    description TEXT,
    price       REAL    NOT NULL,
    category    TEXT    NOT NULL,
    image_url   TEXT,
    available   INTEGER DEFAULT 1
);
CREATE TABLE IF NOT EXISTS orders (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id    INTEGER NOT NULL,
    items      TEXT    NOT NULL,
    total      REAL    NOT NULL,
    status     TEXT    DEFAULT 'pending',
    created_at TEXT    DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
"""

SEED_MENU = [
    ("Espresso Classico",  "Rich double shot with a golden crema",               3.50, "Coffee",  "☕"),
    ("Cappuccino Velvet",  "Silky steamed milk with bold espresso",              4.75, "Coffee",  "☕"),
    ("Cold Brew Reserve",  "18-hour slow-steeped, served over ice",              5.25, "Coffee",  "🧊"),
    ("Latte Classico",     "Smooth espresso with creamy steamed milk",           4.50, "Coffee",  "☕"),
    ("Affogato",           "Vanilla gelato drowned in hot espresso",             6.00, "Dessert", "🍨"),
    ("Matcha Ceremony",    "Ceremonial grade matcha, oat milk foam",             5.50, "Tea",     "🍵"),
    ("Chai Monsoon",       "Spiced black tea with cardamom & ginger",            4.50, "Tea",     "🍵"),
    ("Avocado Toast",      "Sourdough, smashed avo, chilli flakes, poached egg", 9.50, "Food",    "🥑"),
    ("Shakshuka",          "Baked eggs in spiced tomato sauce, feta crumble",   12.50, "Food",    "🍳"),
    ("Acai Sunrise",       "Wild acai, banana, granola, honey drizzle",          8.75, "Food",    "🍓"),
    ("Croissant Butter",   "Flaky French-style, fresh baked at dawn",            4.25, "Pastry",  "🥐"),
    ("Berry Tart",         "Lemon curd, seasonal berries, almond crust",         5.75, "Pastry",  "🫐"),
]

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA)
    if conn.execute("SELECT COUNT(*) FROM menu_items").fetchone()[0] == 0:
        conn.executemany(
            "INSERT INTO menu_items (name, description, price, category, image_url) VALUES (?,?,?,?,?)",
            SEED_MENU,
        )
        print(f"[DB] Seeded {len(SEED_MENU)} menu items.")
    conn.commit()
    conn.close()
    print("[DB] Ready.")

@app.on_event("startup")
def on_startup():
    init_db()

# ── Security ──────────────────────────────────────────────────────────────────

def hash_password(plain: str) -> str:
    return bcrypt.hashpw(plain.encode(), bcrypt.gensalt()).decode()

def verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode(), hashed.encode())

def create_token(user_id: int, email: str) -> str:
    payload = {
        "sub": str(user_id),
        "email": email,
        "exp": datetime.utcnow() + timedelta(minutes=JWT_EXPIRE_MINUTES),
        "iat": datetime.utcnow(),
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    try:
        payload = jwt.decode(credentials.credentials, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return {"user_id": int(payload["sub"]), "email": payload["email"]}
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

# ── Schemas ───────────────────────────────────────────────────────────────────

class RegisterRequest(BaseModel):
    name:     str = Field(..., min_length=2)
    email:    str = Field(..., min_length=5)
    password: str = Field(..., min_length=6)

class LoginRequest(BaseModel):
    email:    str
    password: str

class OrderItem(BaseModel):
    id:    int
    name:  str
    qty:   int
    price: float

class CreateOrderRequest(BaseModel):
    items: List[OrderItem]
    total: float = Field(..., gt=0)

# ── Auth Routes ───────────────────────────────────────────────────────────────

@app.post("/auth/register", status_code=201, tags=["Auth"])
def register(body: RegisterRequest, db: sqlite3.Connection = Depends(get_db)):
    if db.execute("SELECT 1 FROM users WHERE email=?", (body.email,)).fetchone():
        raise HTTPException(400, "Email already registered")
    user_id = db.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?,?,?)",
        (body.name, body.email, hash_password(body.password)),
    ).lastrowid
    db.commit()
    return {"access_token": create_token(user_id, body.email), "token_type": "bearer",
            "name": body.name, "email": body.email}

@app.post("/auth/login", tags=["Auth"])
def login(body: LoginRequest, db: sqlite3.Connection = Depends(get_db)):
    row = db.execute("SELECT * FROM users WHERE email=?", (body.email,)).fetchone()
    if not row or not verify_password(body.password, row["password_hash"]):
        raise HTTPException(401, "Invalid email or password")
    return {"access_token": create_token(row["id"], row["email"]), "token_type": "bearer",
            "name": row["name"], "email": row["email"]}

@app.get("/auth/me", tags=["Auth"])
def get_me(current_user=Depends(get_current_user), db: sqlite3.Connection = Depends(get_db)):
    row = db.execute(
        "SELECT id, name, email, created_at FROM users WHERE id=?", (current_user["user_id"],)
    ).fetchone()
    if not row:
        raise HTTPException(404, "User not found")
    return dict(row)

# ── Menu Routes ───────────────────────────────────────────────────────────────

@app.get("/menu", tags=["Menu"])
def get_menu(db: sqlite3.Connection = Depends(get_db)):
    rows = db.execute("SELECT * FROM menu_items WHERE available=1 ORDER BY category, name").fetchall()
    return [dict(r) for r in rows]

@app.get("/menu/categories", tags=["Menu"])
def get_categories(db: sqlite3.Connection = Depends(get_db)):
    rows = db.execute("SELECT DISTINCT category FROM menu_items WHERE available=1 ORDER BY category").fetchall()
    return [r["category"] for r in rows]

@app.get("/menu/category/{category}", tags=["Menu"])
def get_by_category(category: str, db: sqlite3.Connection = Depends(get_db)):
    rows = db.execute(
        "SELECT * FROM menu_items WHERE category=? AND available=1 ORDER BY name", (category,)
    ).fetchall()
    if not rows:
        raise HTTPException(404, f"No items found in '{category}'")
    return [dict(r) for r in rows]

@app.get("/menu/{item_id}", tags=["Menu"])
def get_menu_item(item_id: int, db: sqlite3.Connection = Depends(get_db)):
    row = db.execute("SELECT * FROM menu_items WHERE id=?", (item_id,)).fetchone()
    if not row:
        raise HTTPException(404, "Item not found")
    return dict(row)

# ── Order Routes ──────────────────────────────────────────────────────────────

@app.post("/orders", status_code=201, tags=["Orders"])
def create_order(
    body: CreateOrderRequest,
    current_user=Depends(get_current_user),
    db: sqlite3.Connection = Depends(get_db),
):
    order_id = db.execute(
        "INSERT INTO orders (user_id, items, total) VALUES (?,?,?)",
        (current_user["user_id"], json.dumps([i.model_dump() for i in body.items]), body.total),
    ).lastrowid
    db.commit()
    return {"order_id": order_id, "status": "pending", "total": body.total, "message": "Order placed!"}

@app.get("/orders", tags=["Orders"])
def get_orders(current_user=Depends(get_current_user), db: sqlite3.Connection = Depends(get_db)):
    rows = db.execute(
        "SELECT * FROM orders WHERE user_id=? ORDER BY created_at DESC", (current_user["user_id"],)
    ).fetchall()
    result = []
    for row in rows:
        o = dict(row)
        o["items"] = json.loads(o["items"])
        result.append(o)
    return result

@app.get("/orders/{order_id}", tags=["Orders"])
def get_order(order_id: int, current_user=Depends(get_current_user), db: sqlite3.Connection = Depends(get_db)):
    row = db.execute("SELECT * FROM orders WHERE id=?", (order_id,)).fetchone()
    if not row:
        raise HTTPException(404, "Order not found")
    o = dict(row)
    if o["user_id"] != current_user["user_id"]:
        raise HTTPException(403, "Access denied")
    o["items"] = json.loads(o["items"])
    return o

# ── Health ────────────────────────────────────────────────────────────────────

@app.get("/", tags=["Health"])
def root():
    return {"app": "Brewed Haven Cafe API", "version": "1.0.0", "status": "ok", "docs": "/docs"}

@app.get("/health", tags=["Health"])
def health():
    return {"status": "healthy"}
