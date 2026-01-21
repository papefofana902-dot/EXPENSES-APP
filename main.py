import streamlit as st
import matplotlib.pyplot as plt
from data import load_expenses, save_expense
from utils import get_float_input, get_date_input, get_category_input
from collections import defaultdict
from datetime import datetime
import pandas as pd

st.set_page_config(page_title="Expense Tracker", layout="wide")

st.title("💰 Expense Tracker")

# Load existing expenses
expenses = load_expenses()

# Sidebar for adding expense
st.sidebar.header("Add New Expense")
with st.sidebar.form("expense_form"):
    date = st.date_input("Expense date")
    category = st.selectbox("Category", ["Food", "Transport", "Rent", "Entertainment", "Other"])
    name = st.text_input("Expense name")
    amount = st.number_input("Amount ($)", min_value=0.0, step=0.01)
    submitted = st.form_submit_button("Add Expense")
    
    if submitted:
        save_expense(date.strftime("%Y-%m-%d"), category, name, amount)
        expenses.append((date.strftime("%Y-%m-%d"), category, name, amount))
        st.success(f"✅ Expense '{name}' of ${amount} saved!")

# Convert expenses to DataFrame for easier handling
if expenses:
    df = pd.DataFrame(expenses, columns=["date", "category", "name", "amount"])
    df["date"] = pd.to_datetime(df["date"])
    df["month"] = df["date"].dt.to_period("M")

    # Show all expenses
    st.subheader("📄 All Expenses")
    st.dataframe(df)

    # Total by category
    st.subheader("📊 Total by Category")
    totals = df.groupby("category")["amount"].sum()
    st.bar_chart(totals)

    # Monthly summaries (total spent per month)
    st.subheader("📅 Monthly Total Spending")
    monthly_totals = df.groupby("month")["amount"].sum()
    st.line_chart(monthly_totals)

    # Monthly breakdown by category
    st.subheader("📈 Monthly Spending by Category")
    monthly_category = df.pivot_table(index="month", columns="category", values="amount", aggfunc="sum", fill_value=0)
    st.dataframe(monthly_category)
    st.area_chart(monthly_category)

    # Category pie chart
    st.subheader("🥧 Overall Spending Distribution")
    fig1, ax1 = plt.subplots()
    ax1.pie(totals, labels=totals.index, autopct='%1.1f%%', startangle=90)
    ax1.axis('equal')
    st.pyplot(fig1)

else:
    st.info("No expenses yet. Add some using the sidebar!")


