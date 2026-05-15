from db.database import get_connection


SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    name         TEXT    NOT NULL,
    email        TEXT    UNIQUE NOT NULL,
    password_hash TEXT   NOT NULL,
    created_at   TEXT    DEFAULT CURRENT_TIMESTAMP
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
    items      TEXT    NOT NULL,   -- JSON array
    total      REAL    NOT NULL,
    status     TEXT    DEFAULT 'pending',
    created_at TEXT    DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
);
"""

SEED_MENU = [
    ("Espresso Classico",  "Rich double shot with a golden crema",              3.50,  "Coffee",  "☕"),
    ("Cappuccino Velvet",  "Silky steamed milk with bold espresso",             4.75,  "Coffee",  "☕"),
    ("Cold Brew Reserve",  "18-hour slow-steeped, served over ice",             5.25,  "Coffee",  "🧊"),
    ("Latte Classico",     "Smooth espresso with creamy steamed milk",          4.50,  "Coffee",  "☕"),
    ("Affogato",           "Vanilla gelato drowned in hot espresso",            6.00,  "Dessert", "🍨"),
    ("Matcha Ceremony",    "Ceremonial grade matcha, oat milk foam",            5.50,  "Tea",     "🍵"),
    ("Chai Monsoon",       "Spiced black tea with cardamom & ginger",           4.50,  "Tea",     "🍵"),
    ("Avocado Toast",      "Sourdough, smashed avo, chilli flakes, poached egg",9.50, "Food",    "🥑"),
    ("Shakshuka",          "Baked eggs in spiced tomato sauce, feta crumble",  12.50,  "Food",    "🍳"),
    ("Acai Sunrise",       "Wild acai, banana, granola, honey drizzle",         8.75,  "Food",    "🍓"),
    ("Croissant Butter",   "Flaky French-style, fresh baked at dawn",           4.25,  "Pastry",  "🥐"),
    ("Berry Tart",         "Lemon curd, seasonal berries, almond crust",        5.75,  "Pastry",  "🫐"),
]


def init_db():
    """Create tables and seed menu if empty."""
    conn = get_connection()
    cursor = conn.cursor()

    # Create tables
    cursor.executescript(SCHEMA)

    # Seed menu
    cursor.execute("SELECT COUNT(*) FROM menu_items")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO menu_items (name, description, price, category, image_url) "
            "VALUES (?, ?, ?, ?, ?)",
            SEED_MENU,
        )
        print(f"[DB] Seeded {len(SEED_MENU)} menu items.")

    conn.commit()
    conn.close()
    print("[DB] Initialised successfully.")
