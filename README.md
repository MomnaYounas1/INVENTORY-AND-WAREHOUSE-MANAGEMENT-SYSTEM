# Inventory & Warehouse Management System

A Streamlit + SQLite app for products, stock, suppliers, purchases, sales (with per-item discounts),
invoices, reports, demand forecasting and alerts.

## Project structure

```
inventory_system/
├── app.py                  Entry point: page setup, login, sidebar menu, page routing
├── requirements.txt        Python packages (streamlit, pandas, numpy)
├── inventory.db            SQLite database (created automatically if missing)
├── README.md
│
├── backend/                Database + business rules. No Streamlit code in here.
│   ├── config.py           Settings: database path, roles, demo users, payment options
│   ├── database.py         Tables, automatic upgrades, read_df() / execute() helpers
│   ├── auth.py             Login, User (role permissions), user creation
│   ├── products.py         Products and stock levels
│   ├── suppliers.py        Supplier records
│   ├── purchases.py        Purchase orders; receiving an order adds stock
│   ├── sales.py            Multi-item sales, per-item discounts, stock checks
│   ├── billing.py          Invoices
│   ├── analytics.py        Numbers for the dashboard and reports
│   ├── forecasting.py      Demand forecast, days of stock left, suggested order, accuracy check
│   ├── sample_data.py      Demo data loader
│   └── utils.py            money() formatter
│
├── views/                  One file per page (the screens). Each has render(user).
│   ├── login.py            dashboard.py      products.py     inventory.py
│   ├── suppliers.py        purchases.py      sales.py        billing.py
│   ├── analytics.py        forecasting.py    alerts.py       users.py
│
└── tests/
    └── test_backend.py     Automated checks for the backend (uses a temporary database)
```

How it fits together: `app.py` shows the right page from `views/`; a page calls functions in `backend/`;
`backend/` reads and writes `inventory.db`.

## Setup (VS Code, Windows)

Open the `inventory_system` folder in VS Code (File > Open Folder; choose the folder that directly contains `app.py`).
In the terminal:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell refuses to activate the venv, run once: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
Next time you only need `venv\Scripts\activate` and `streamlit run app.py`.

Open the **Local URL** shown in the terminal (http://localhost:8501).

## Demo logins

| Role    | Username  | Password     | Can do |
|---------|-----------|--------------|--------|
| Admin   | `admin`   | `admin123`   | Everything, incl. products, suppliers, purchases, users |
| Manager | `manager` | `manager123` | Sales **with discounts**, reports, forecasts |
| Staff   | `staff`   | `staff123`   | Sales at full price, reports, forecasts |

## Sample data

Log in as admin. On an empty system the Dashboard shows a **Load sample data** button: it adds
4 suppliers, 12 products, purchases and ~75 days of sales so every page has something to show.

## Run the tests

```powershell
python -m unittest discover tests -v
```

## Notes

- Classroom project, not production-ready. Passwords are stored as plain text; change the demo passwords
  and add password hashing before using real business data.
- Purchases support one product per order. Sales support many items per sale.
- Forecasting is a statistical model (smoothed recent sales + damped trend + weekday pattern), not a trained
  machine-learning model. The page shows its own accuracy check against a plain 7-day average.
- Back up `inventory.db` before making changes.
