from datetime import datetime

CATEGORIES = ["Food", "Transport", "Rent", "Entertainment", "Other"]

def get_float_input(prompt):
    while True:
        value = input(prompt)
        value = value.replace("$", "").strip()  # remove $ if user typed it
        try:
            return float(value)
        except ValueError:
            print("❌ Invalid amount. Please enter a number.")

def get_date_input(prompt):
    date_str = input(f"{prompt} (YYYY-MM-DD, leave blank for today): ").strip()
    if not date_str:
        return datetime.today().strftime("%Y-%m-%d")
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return date_str
    except ValueError:
        print("❌ Invalid date format. Using today’s date instead.")
        return datetime.today().strftime("%Y-%m-%d")

def get_category_input():
    while True:
        category = input(f"Category ({', '.join(CATEGORIES)}): ").strip().title()
        if category in CATEGORIES:
            return category
        else:
            print(f"❌ Invalid category. Choose from: {', '.join(CATEGORIES)}")
