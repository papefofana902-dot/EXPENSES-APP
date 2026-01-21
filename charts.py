import csv
from collections import defaultdict
import matplotlib.pyplot as plt

FILE_NAME = "expenses.csv"


def show_total_by_category():
    totals = defaultdict(float)

    with open(FILE_NAME, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            totals[row["category"]] += float(row["amount"])

    categories = list(totals.keys())
    amounts = list(totals.values())

    plt.figure()
    plt.pie(amounts, labels=categories, autopct="%1.1f%%")
    plt.title("Expenses by Category")
    plt.show()


def show_monthly_summary():
    monthly_totals = defaultdict(float)

    with open(FILE_NAME, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            month = row["date"][:7]  # YYYY-MM
            monthly_totals[month] += float(row["amount"])

    months = list(monthly_totals.keys())
    totals = list(monthly_totals.values())

    plt.figure()
    plt.bar(months, totals)
    plt.title("Monthly Expense Summary")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.show()
