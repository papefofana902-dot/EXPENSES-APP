import streamlit as st
import pandas as pd
from datetime import date
from pathlib import Path

# ------------------ CONFIG ------------------
st.set_page_config(page_title="Expense Tracker", page_icon="💸", layout="centered")

DATA_FILE = Path("expenses.csv")

# ------------------ FUNCTIONS ------------------
def load_data():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame(columns=["Date", "Category", "Amount", "Note"])

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

# ------------------ APP ------------------
st.title("💸 Expense Tracker")
st.write("Track your daily and monthly expenses easily")

df = load_data()

# -------- ADD EXPENSE --------
with st.form("add_expense"):
    st.subheader("➕ Add New Expense")
    exp_date = st.date_input("Date", value=date.today())
    category = st.text_input("Category (e.g. Food, Transport)")
    amount = st.number_input("Amount", min_value=0.0, step=1.0)
    note = st.text_input("Note (optional)")
    submitted = st.form_submit_button("Add Expense")

    if submitted:
        if category == "":
            st.warning("⚠️ Category cannot be empty")
        else:
            new_row = {
                "Date": exp_date,
                "Category": category,
                "Amount": amount,
                "Note": note
            }
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
            save_data(df)
            st.success("✅ Expense added successfully")

# -------- VIEW DATA --------
st.subheader("📊 All Expenses")
if df.empty:
    st.info("No expenses added yet.")
else:
    st.dataframe(df, use_container_width=True)
    st.write(f"### 💰 Total Spent: **{df['Amount'].sum()}**")

# -------- FOOTER --------
st.markdown("---")
st.caption("Built with ❤️ using Streamlit")




