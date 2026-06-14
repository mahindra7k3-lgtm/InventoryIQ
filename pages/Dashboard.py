import streamlit as st
import sqlite3

st.title("Dashboard")

conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM products")
total_products = cursor.fetchone()[0]

cursor.execute("SELECT SUM(quantity) FROM products")
total_inventory = cursor.fetchone()[0]

cursor.execute("""
SELECT product_name, quantity
FROM products
ORDER BY quantity ASC
LIMIT 5
""")

slow_products = cursor.fetchall()

st.metric("Total Products", total_products)
st.metric("Total Inventory", total_inventory)

st.subheader("Low Stock Products")

for product, qty in slow_products:
    st.write(f"{product}: {qty} left")

conn.close()