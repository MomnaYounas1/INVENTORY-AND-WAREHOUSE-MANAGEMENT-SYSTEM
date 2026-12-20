"""Inventory & Warehouse Management System - entry point.

Run with:  streamlit run app.py

  app.py      this file: page setup, login, sidebar menu, page routing
  backend/    database + business logic (no Streamlit code)
  views/      one file per page (the screens)
  tests/      automated checks for the backend
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # so `backend` and `views` always import

import streamlit as st
from backend.auth import User
from backend.database import init_db
from views import (alerts, analytics, billing, dashboard, forecasting, inventory,
                   login, products, purchases, sales, suppliers, users)

st.set_page_config(page_title="Inventory & Warehouse Management", page_icon="📦", layout="wide")
init_db()

# Menu: page title -> screen. Pages in ADMIN_ONLY are hidden from Manager and Staff.
PAGES = {
    "Dashboard": dashboard.render,
    "Products": products.render,
    "Inventory": inventory.render,
    "Suppliers": suppliers.render,
    "Purchases": purchases.render,
    "Sales": sales.render,
    "Billing / Invoices": billing.render,
    "Reporting & Analytics": analytics.render,
    "Demand Forecasting": forecasting.render,
    "Alerts & Notifications": alerts.render,
    "User Management": users.render,
}
ADMIN_ONLY = {"User Management"}

# ---------------- login ----------------
st.session_state.setdefault("user", None)
st.session_state.setdefault("role", None)
if not st.session_state.user:
    login.render()
    st.stop()

user = User(st.session_state.user, st.session_state.role)

# ---------------- sidebar ----------------
st.sidebar.title("📦 Warehouse System")
st.sidebar.write(f"Signed in: **{user.username}** ({user.role})")
menu = [name for name in PAGES if user.is_admin or name not in ADMIN_ONLY]
page = st.sidebar.radio("Navigation", menu)
if st.sidebar.button("Log out"):
    st.session_state.user = None
    st.session_state.role = None
    st.rerun()

# ---------------- show the selected page ----------------
PAGES[page](user)

st.sidebar.caption("Student project starter • SQLite database")
