import streamlit as st
import sqlite3
from datetime import date

conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

cursor.execute("SELECT id, product_name FROM products")
products = cursor.fetchall()

product_names = {p[1]: p[0] for p in products}

st.title("Record Sale")

selected = st.selectbox(
    "Select Product",
    list(product_names.keys())
)

qty = st.number_input(
    "Quantity Sold",
    min_value=1
)

sale_date = st.date_input("Sale Date", value=date.today())

if st.button("Save Sale"):

    product_id = product_names[selected]

    cursor.execute(
        """
        INSERT INTO sales
        (product_id, quantity_sold, sale_date)
        VALUES (?, ?, ?)
        """,
        (product_id, qty, str(sale_date))
    )

    cursor.execute(
        """
        UPDATE products
        SET quantity = quantity - ?
        WHERE id = ?
        """,
        (qty, product_id)
    )

    conn.commit()

    st.success("Sale Recorded!")

conn.close()