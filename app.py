"""
Small Flask backend example for the Online Grocery Shopping System.
Install dependencies: pip install flask mysql-connector-python
Create the database by running database.sql, then set DB credentials
using environment variables before running this file.
"""
import os
from flask import Flask, jsonify, request
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "online_grocery")
    )

@app.get("/api/products")
def get_products():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(
        "SELECT product_id, name, price, stock FROM products WHERE stock > 0"
    )
    products = cursor.fetchall()
    cursor.close()
    connection.close()
    return jsonify(products)

@app.post("/api/orders")
def create_order():
    data = request.get_json(silent=True) or {}
    customer_id = data.get("customer_id")
    items = data.get("items", [])
    payment_method = data.get("payment_method", "COD")

    if not customer_id or not items:
        return jsonify({"error": "customer_id and items are required"}), 400

    connection = get_db_connection()
    cursor = connection.cursor()
    try:
        total = 0
        for item in items:
            cursor.execute(
                "SELECT price, stock FROM products WHERE product_id = %s",
                (item["product_id"],)
            )
            row = cursor.fetchone()
            quantity = int(item.get("quantity", 0))
            if row is None or quantity <= 0 or row[1] < quantity:
                connection.rollback()
                return jsonify({"error": "Invalid product or insufficient stock"}), 400
            total += float(row[0]) * quantity

        cursor.execute(
            """INSERT INTO orders (customer_id, total_amount, payment_method, status)
               VALUES (%s, %s, %s, %s)""",
            (customer_id, total, payment_method, "Order Placed")
        )
        order_id = cursor.lastrowid

        for item in items:
            product_id = int(item["product_id"])
            quantity = int(item["quantity"])
            cursor.execute(
                "SELECT price FROM products WHERE product_id = %s", (product_id,)
            )
            price = cursor.fetchone()[0]
            cursor.execute(
                """INSERT INTO order_items (order_id, product_id, quantity, unit_price)
                   VALUES (%s, %s, %s, %s)""",
                (order_id, product_id, quantity, price)
            )
            cursor.execute(
                "UPDATE products SET stock = stock - %s WHERE product_id = %s",
                (quantity, product_id)
            )

        connection.commit()
        return jsonify({"message": "Order created", "order_id": order_id,
                        "total_amount": round(total, 2)}), 201
    except (KeyError, ValueError, mysql.connector.Error) as error:
        connection.rollback()
        return jsonify({"error": str(error)}), 400
    finally:
        cursor.close()
        connection.close()

if __name__ == "__main__":
    app.run(debug=True)
