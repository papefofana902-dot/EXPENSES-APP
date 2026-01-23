import streamlit as st
import pandas as pd
from pathlib import Path

# ------------------ config ------------------
DATA_FILE = Path("expenses.csv")

st.set_page_config(page_title="Expense Tracker", layout="centered")
st.title("💸 Expense Tracker")
st.write("Track your daily and monthly expenses easily")

# ------------------ helpers ------------------
def load_expenses():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE)
    else:
        return pd.DataFrame(columns=["date", "category", "amount", "note"])

def save_expenses(df):
    df.to_csv(DATA_FILE, index=False)

# ------------------ load data ------------------
df = load_expenses()

# ------------------ add expense ------------------
st.subheader("➕ Add New Expense")
with st.form("add_expense", clear_on_submit=True):
    date = st.date_input("Date")
    category = st.text_input("Category (e.g. Food, Transport)")
    amount = st.number_input("Amount", min_value=0.0, step=0.5)
    note = st.text_input("Note (optional)")
    submitted = st.form_submit_button("Add Expense")

    if submitted:
        new_row = {"date": date, "category": category, "amount": amount, "note": note}
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        save_expenses(df)
        st.success("Expense added successfully!")

# ------------------ show expenses ------------------
st.subheader("📊 All Expenses")
if df.empty:
    st.info("No expenses yet.")
else:
    st.dataframe(df, use_container_width=True)

    # ------------------ total spent ------------------
    total = df["amount"].sum()
    st.write(f"### 💰 Total Spent: **{total:.2f}**")

    # ------------------ expense chart ------------------
    st.subheader("📈 Expenses by Category")
    chart_data = df.groupby("category")["amount"].sum()
    st.bar_chart(chart_data)
