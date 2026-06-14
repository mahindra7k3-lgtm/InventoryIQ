import requests
import streamlit as st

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
st.subheader("📰 Latest Retail News")

api_key = st.secrets["NEWS_API_KEY"]

url = (
    f"https://newsapi.org/v2/everything?"
    f"q=retail business&sortBy=publishedAt&apiKey={api_key}"
)

response = requests.get(url)
data = response.json()

if data.get("status") == "ok":
    for article in data["articles"][:5]:
        st.markdown(f"**{article['title']}**")
        st.write(article["source"]["name"])
        st.write(article["description"])
        st.write(article["url"])
        st.write("---")
else:
    st.error("Unable to fetch news.")