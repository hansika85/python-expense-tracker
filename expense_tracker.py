import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    try:
        amount = float(input("Enter amount (₹): "))
        if amount <= 0:
            print("Amount must be greater than 0.")
            return
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    category = input("Enter category (Food, Travel, Bills, Other): ").strip().title()
    note = input("Enter a short note: ").strip()
    date = datetime.now().strftime("%Y-%m-%d %H:%M")

    expenses.append({
        "date": date,
        "amount": amount,
        "category": category,
        "note": note
    })
    save_expenses(expenses)
    print("✅ Expense added successfully!")

def main():
    expenses = load_expenses()
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
