import streamlit as st
import sqlite3
from datetime import date

st.title("Add Product")

name = st.text_input("Product Name")
category = st.text_input("Category")
quantity = st.number_input("Quantity", min_value=1)
cost = st.number_input("Cost Price", min_value=0.0)
purchase_date = st.date_input("Purchase Date", value=date.today())

if st.button("Save Product"):
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO products
        (product_name, category, quantity, purchase_date, cost_price)
        VALUES (?, ?, ?, ?, ?)
        """,
        (name, category, quantity, str(purchase_date), cost)
    )

    conn.commit()
    conn.close()

    st.success("Product Added Successfully!")