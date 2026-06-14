import streamlit as st
import sqlite3

from utils.promotion_engine import get_action

st.title("Slow-Moving Product Alerts")

conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

cursor.execute("""
SELECT
    p.product_name,
    MAX(s.sale_date)
FROM products p
LEFT JOIN sales s
ON p.id = s.product_id
GROUP BY p.id
""")

results = cursor.fetchall()

for name, last_sale in results:

    if last_sale:

        days, action = get_action(last_sale)

        if action != "Normal":

            st.warning(
                f"{name}: No sales for {days} days"
            )

            st.write(
                f"Suggested Action: {action}"
            )

conn.close()