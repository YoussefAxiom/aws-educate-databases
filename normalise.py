"""Normalisation exercise from AWS Educate Getting Started with Databases.

Start from one flat orders table and migrate it to third normal form:
  orders(id, customer_name, customer_city, product_name, product_price, quantity)
  -> customers(id, name, city)
  -> products(id, name, price)
  -> orders(id, customer_id)
  -> order_lines(order_id, product_id, quantity)

The script builds the flat table in SQLite, runs the migration and checks that
the normalised schema reproduces the same order totals as the flat one.
"""
import pathlib
import sqlite3

HERE = pathlib.Path(__file__).parent

FLAT = """
CREATE TABLE flat_orders (
    order_id      INTEGER,
    customer_name TEXT,
    customer_city TEXT,
    product_name  TEXT,
    product_price REAL,
    quantity      INTEGER
);
"""

SEED = """
INSERT INTO flat_orders VALUES
 (1,'Youssef','Cairo','Laptop',12000,1),
 (1,'Youssef','Cairo','Mouse',150,2),
 (2,'Mona','Giza','Laptop',12000,1),
 (3,'Ali','Cairo','Keyboard',300,1);
"""

NORMALISED = """
CREATE TABLE customers (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL
);

CREATE TABLE products (
    id    INTEGER PRIMARY KEY,
    name  TEXT NOT NULL,
    price REAL NOT NULL
);

CREATE TABLE orders (
    id          INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id)
);

CREATE TABLE order_lines (
    order_id   INTEGER NOT NULL REFERENCES orders(id),
    product_id INTEGER NOT NULL REFERENCES products(id),
    quantity   INTEGER NOT NULL CHECK (quantity > 0),
    PRIMARY KEY (order_id, product_id)
);
"""

MIGRATE = """
INSERT INTO customers (name, city)
SELECT DISTINCT customer_name, customer_city FROM flat_orders ORDER BY customer_name;

INSERT INTO products (name, price)
SELECT product_name, MIN(product_price) FROM flat_orders GROUP BY product_name;

INSERT INTO orders (id, customer_id)
SELECT DISTINCT f.order_id, c.id
FROM flat_orders f
JOIN customers c ON c.name = f.customer_name
ORDER BY f.order_id;

INSERT INTO order_lines (order_id, product_id, quantity)
SELECT f.order_id, p.id, f.quantity
FROM flat_orders f
JOIN products p ON p.name = f.product_name;
"""

TOTALS_FLAT = """
SELECT order_id, SUM(product_price * quantity) FROM flat_orders GROUP BY order_id ORDER BY order_id;
"""

TOTALS_NORMALISED = """
SELECT o.id, SUM(p.price * l.quantity)
FROM orders o
JOIN order_lines l ON l.order_id = o.id
JOIN products p ON p.id = l.product_id
GROUP BY o.id
ORDER BY o.id;
"""


def build_flat() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.executescript(FLAT + SEED)
    return conn


def migrate(conn: sqlite3.Connection) -> sqlite3.Connection:
    conn.executescript(NORMALISED + MIGRATE)
    return conn


def totals(conn: sqlite3.Connection, query: str):
    return conn.execute(query).fetchall()


if __name__ == "__main__":
    flat = build_flat()
    normalised = migrate(build_flat())
    print("flat      ", totals(flat, TOTALS_FLAT))
    print("normalised", totals(normalised, TOTALS_NORMALISED))
