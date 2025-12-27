import sqlite3

db = sqlite3.connect("database.db")
cursor = db.cursor()

# ---------- Таблица заказов ----------
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    phone TEXT NOT NULL,
    telegram TEXT NOT NULL,
    email TEXT NOT NULL,
    services TEXT NOT NULL
)
""")

# ---------- Таблица отзывов ----------
cursor.execute("""
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
    comment TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

db.commit()
db.close()

print("✅ База данных успешно инициализирована (orders + reviews).")
