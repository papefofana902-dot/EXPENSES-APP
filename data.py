import csv
import os

FILE_NAME = "expenses.csv"


def load_expenses():
    expenses = []

    # If file does not exist, return empty list
    if not os.path.exists(FILE_NAME):
        return expenses

    with open(FILE_NAME, mode="r", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            # Skip bad or incomplete rows
            if len(row) != 4:
                continue

            date, category, name, amount = row
            try:
                expenses.append((date, category, name, float(amount)))
            except ValueError:
                continue

    return expenses


def save_expense(date, category, name, amount):
    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)

        # Write header only once
        if not file_exists:
            writer.writerow(["date", "category", "name", "amount"])

        writer.writerow([date, category, name, amount])
