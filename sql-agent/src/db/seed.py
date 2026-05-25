"""Seed the database with sample e-commerce data."""
import os
import random
from datetime import datetime, timedelta

import psycopg2

random.seed(42)


def main():
    conn = psycopg2.connect(os.getenv("DB_URL", "postgresql://agent_user:agent_pass@postgres:5432/ecommerce"))
    cur = conn.cursor()
    
    # Schema
    cur.execute("""
        DROP TABLE IF EXISTS orders, customers, products CASCADE;
        
        CREATE TABLE customers (
            customer_id TEXT PRIMARY KEY,
            name TEXT,
            email TEXT,
            country TEXT,
            signup_date DATE
        );
        
        CREATE TABLE products (
            product_id TEXT PRIMARY KEY,
            name TEXT,
            category TEXT,
            price NUMERIC
        );
        
        CREATE TABLE orders (
            order_id TEXT PRIMARY KEY,
            customer_id TEXT REFERENCES customers(customer_id),
            product_id TEXT REFERENCES products(product_id),
            order_date DATE,
            quantity INT,
            total_amount NUMERIC,
            status TEXT
        );
    """)
    
    # Customers
    countries = ["TR", "DE", "US", "UK", "FR", "IT", "ES", "NL"]
    for i in range(1, 501):
        cur.execute("""
            INSERT INTO customers (customer_id, name, email, country, signup_date)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            f"C{i:05d}",
            f"Customer {i}",
            f"customer{i}@example.com",
            random.choice(countries),
            datetime(2024, 1, 1) + timedelta(days=random.randint(0, 730)),
        ))
    
    # Products
    categories = ["Electronics", "Clothing", "Books", "Home", "Sports"]
    for i in range(1, 101):
        cur.execute("""
            INSERT INTO products (product_id, name, category, price)
            VALUES (%s, %s, %s, %s)
        """, (
            f"P{i:04d}",
            f"Product {i}",
            random.choice(categories),
            round(random.uniform(5, 500), 2),
        ))
    
    # Orders
    statuses = ["delivered", "shipped", "pending", "cancelled"]
    weights = [0.7, 0.15, 0.1, 0.05]
    for i in range(1, 2001):
        qty = random.randint(1, 5)
        cur.execute("""
            INSERT INTO orders (order_id, customer_id, product_id, order_date, quantity, total_amount, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            f"O{i:06d}",
            f"C{random.randint(1, 500):05d}",
            f"P{random.randint(1, 100):04d}",
            datetime(2025, 1, 1) + timedelta(days=random.randint(0, 500)),
            qty,
            round(random.uniform(10, 1000), 2),
            random.choices(statuses, weights=weights)[0],
        ))
    
    conn.commit()
    cur.execute("SELECT COUNT(*) FROM customers")
    print(f"Customers: {cur.fetchone()[0]}")
    cur.execute("SELECT COUNT(*) FROM products")
    print(f"Products: {cur.fetchone()[0]}")
    cur.execute("SELECT COUNT(*) FROM orders")
    print(f"Orders: {cur.fetchone()[0]}")
    print("Done.")


if __name__ == "__main__":
    main()
