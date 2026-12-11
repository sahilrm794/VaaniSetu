"""Load the bundled sample datasets into an empty VaaniSetu database.

Run: python -m vaanisetu.seed_data
Existing rows are never replaced. Delete or move a disposable database yourself
if you deliberately want a fresh dataset.
"""
import json
from pathlib import Path

from .db.db_utils import get_connection

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_json(name):
    with (DATA_DIR / name).open(encoding="utf-8") as file:
        return json.load(file)


def seed_database():
    products = load_json("product_catalog.json")
    orders = load_json("order_database.json")
    faqs = load_json("product_faqs.json")
    conn = get_connection()
    try:
        conn.execute("BEGIN IMMEDIATE")
        tables = ("products", "orders", "order_items", "product_faqs", "customers", "return_requests")
        if any(conn.execute(f"SELECT 1 FROM {table} LIMIT 1").fetchone() for table in tables):
            raise RuntimeError("Database contains data; refusing to seed or overwrite it.")
        fields = ("product_id", "product_name", "category", "price", "stock_available", "rating", "review_count", "description", "discount_percentage", "return_eligible", "delivery_time_days")
        conn.executemany(
            f"INSERT INTO products ({', '.join(fields)}) VALUES ({', '.join('?' for _ in fields)})",
            [tuple(product.get(field) for field in fields) for product in products],
        )
        # The order source has no total, item prices, quantities or delivery dates.
        # Store NULL for unknown prices and delivery dates; quantity defaults to one.
        conn.executemany(
            "INSERT INTO orders (order_id, customer_id, order_status, order_date) VALUES (?, ?, ?, ?)",
            [(o["order_id"], o["customer_id"], o["order_status"], o["order_date"]) for o in orders],
        )
        conn.executemany(
            "INSERT INTO order_items (order_id, product_id, product_name) VALUES (?, ?, ?)",
            [(o["order_id"], item["product_id"], item["product_name"]) for o in orders for item in o["products"]],
        )
        conn.executemany(
            "INSERT INTO product_faqs (product_id, question, answer) VALUES (?, ?, ?)",
            [(entry["product_id"], faq["question"], faq["answer"]) for entry in faqs for faq in entry["faqs"]],
        )
        conn.commit()
        return len(products), len(orders), sum(len(entry["faqs"]) for entry in faqs)
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


if __name__ == "__main__":
    try:
        product_count, order_count, faq_count = seed_database()
        print(f"Loaded {product_count} products, {order_count} orders and {faq_count} FAQs.")
    except (OSError, ValueError, KeyError, RuntimeError) as exc:
        raise SystemExit(str(exc)) from exc
