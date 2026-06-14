import database

database.create_tables()
import streamlit as st

st.set_page_config(
    page_title="Smart Inventory System",
    layout="wide"
)

st.title("📦 Smart Inventory Management")

st.write("""
Welcome to the Smart Inventory Management System.

This application helps retailers identify slow-moving products
and recommends promotional strategies to improve sales.
""")

st.success("Select a module from the sidebar.")