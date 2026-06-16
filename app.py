from calendar import month_name
from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st


DATA_FILE = Path(__file__).parent / "expenses.csv"
COLUMNS = ["Date", "Category", "Amount", "Note"]
CATEGORIES = ["Food", "Travel", "Books", "Rent", "Mobile", "Entertainment", "Other"]


def create_csv_file():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not DATA_FILE.exists():
        pd.DataFrame(columns=COLUMNS).to_csv(DATA_FILE, index=False)


def load_expenses():
    create_csv_file()
    expenses = pd.read_csv(DATA_FILE)

    for column in COLUMNS:
        if column not in expenses.columns:
            expenses[column] = ""

    expenses = expenses[COLUMNS]
    expenses["Date"] = pd.to_datetime(expenses["Date"], errors="coerce")
    expenses["Amount"] = pd.to_numeric(expenses["Amount"], errors="coerce").fillna(0)

    return expenses


def save_expenses(expenses):
    expenses = expenses[COLUMNS].copy()
    expenses["Date"] = pd.to_datetime(expenses["Date"], errors="coerce").dt.strftime("%Y-%m-%d")
    expenses.to_csv(DATA_FILE, index=False)


def format_money(amount):
    return f"Rs. {amount:,.0f}"


st.set_page_config(
    page_title="Student Expense Tracker",
    page_icon="$",
    layout="wide",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }
        .stApp {
            background: #0f172a;
            color: #f8fafc;
        }
        section[data-testid="stSidebar"] {
            background: #111827;
            border-right: 1px solid rgba(148, 163, 184, 0.18);
        }
        div[data-testid="stMetric"] {
            background: rgba(17, 24, 39, 0.82);
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 10px;
            padding: 16px;
            box-shadow: 0 1px 10px rgba(0, 0, 0, 0.20);
        }
        div[data-testid="stMetric"] * {
            color: #f8fafc !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Student Expense Tracker")
st.caption("A small dashboard to record daily expenses and understand monthly spending.")

expenses = load_expenses()


# Sidebar controls
with st.sidebar:
    st.header("Budget")
    monthly_budget = st.number_input("Monthly budget", min_value=0, value=10000, step=500)

    st.header("Filters")
    selected_category = st.selectbox("Category", ["All"] + CATEGORIES)
    selected_month = st.selectbox("Month", ["All"] + list(month_name)[1:])


# Dashboard calculations
filtered_expenses = expenses.copy()

if selected_category != "All":
    filtered_expenses = filtered_expenses[filtered_expenses["Category"] == selected_category]

if selected_month != "All":
    filtered_expenses = filtered_expenses[filtered_expenses["Date"].dt.month_name() == selected_month]

today = pd.Timestamp.today()
this_month_expenses = expenses[
    (expenses["Date"].dt.month == today.month) & (expenses["Date"].dt.year == today.year)
]

total_spent = expenses["Amount"].sum()
spent_this_month = this_month_expenses["Amount"].sum()
budget_left = monthly_budget - spent_this_month

if expenses.empty:
    top_category = "No data"
else:
    category_totals = expenses.groupby("Category")["Amount"].sum().sort_values(ascending=False)
    top_category = category_totals.index[0] if not category_totals.empty else "No data"


# Summary cards
card1, card2, card3, card4 = st.columns(4)
card1.metric("Total Spent", format_money(total_spent))
card2.metric("This Month", format_money(spent_this_month))
card3.metric("Budget Left", format_money(budget_left))
card4.metric("Top Category", top_category)

st.divider()


# Charts
chart1, chart2 = st.columns(2)

with chart1:
    st.subheader("Category-wise Spending")

    if filtered_expenses.empty:
        st.info("No expenses to show for this filter.")
    else:
        category_chart = (
            filtered_expenses.groupby("Category", as_index=False)["Amount"]
            .sum()
            .sort_values("Amount", ascending=False)
        )
        st.bar_chart(category_chart, x="Category", y="Amount")

with chart2:
    st.subheader("Monthly Trend")

    if filtered_expenses.empty:
        st.info("No expenses to show for this filter.")
    else:
        monthly_chart = filtered_expenses.dropna(subset=["Date"]).copy()
        monthly_chart["Month"] = monthly_chart["Date"].dt.to_period("M").astype(str)
        monthly_chart = monthly_chart.groupby("Month", as_index=False)["Amount"].sum()

        if len(monthly_chart) < 2:
            st.info("Monthly trend needs expenses from at least two different months.")
        else:
            st.line_chart(monthly_chart, x="Month", y="Amount")

st.divider()


# Add expense form
with st.form("add_expense_form", clear_on_submit=True):
    st.subheader("Add Expense")

    col1, col2 = st.columns(2)

    with col1:
        amount = st.number_input("Amount", min_value=1, step=10)
        expense_date = st.date_input("Date", value=date.today())

    with col2:
        category = st.selectbox("Category", CATEGORIES)
        note = st.text_input("Note", placeholder="Example: lunch, bus pass, notebook")

    submitted = st.form_submit_button("Save Expense", use_container_width=True)

    if submitted:
        new_expense = pd.DataFrame(
            [
                {
                    "Date": pd.to_datetime(expense_date),
                    "Category": category,
                    "Amount": float(amount),
                    "Note": note.strip(),
                }
            ]
        )

        expenses = pd.concat([expenses, new_expense], ignore_index=True)
        save_expenses(expenses)
        st.success("Expense saved.")
        st.rerun()

st.divider()


# Expense records
st.subheader("Expense Records")

if filtered_expenses.empty:
    st.info("No expense records found.")
else:
    table_data = filtered_expenses.sort_values("Date", ascending=False).copy()
    table_data["Date"] = table_data["Date"].dt.strftime("%Y-%m-%d").fillna("")
    table_data["Amount"] = table_data["Amount"].map(format_money)

    st.dataframe(table_data, use_container_width=True, hide_index=True)
