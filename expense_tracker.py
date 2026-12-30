import csv
import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"
CSV_FILE_NAME = "expenses_export.csv"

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
    if not category:
        category = "Other"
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

def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    print(f"{'Date':<18} | {'Category':<12} | {'Amount':<10} | {'Note'}")
    print("-" * 60)
    for exp in expenses:
        print(f"{exp['date']:<18} | {exp['category']:<12} | ₹{exp['amount']:<9.2f} | {exp['note']}")

def show_summary(expenses):
    if not expenses:
        print("\nNo expenses to summarize.")
        return

    total = sum(exp["amount"] for exp in expenses)
    category_totals = {}
    for exp in expenses:
        cat = exp["category"]
        category_totals[cat] = category_totals.get(cat, 0) + exp["amount"]

    print("\n--- Spending Summary ---")
    print(f"Total Spent: ₹{total:.2f}")
    print("\nBy Category:")
    for cat, amt in category_totals.items():
        print(f"  - {cat}: ₹{amt:.2f}")

def export_to_csv(expenses):
    if not expenses:
        print("\nNo expenses available to export.")
        return

    with open(CSV_FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "category", "amount", "note"])
        writer.writeheader()
        writer.writerows(expenses)

    print(f"✅ Exported {len(expenses)} expenses to '{CSV_FILE_NAME}'!")

def main():
    expenses = load_expenses()
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Spending Summary")
        print("4. Export to CSV")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            export_to_csv(expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

