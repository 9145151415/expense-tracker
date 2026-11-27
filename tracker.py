import os
import json
from expense import Expense

class ExpenseTracker:
    def view_summary(self):
        if not self.expenses:
            print("No expenses recorded yet.")
            return

        total = 0
        category_totals = {}

        for expense in self.expenses:
            amount = float(expense["amount"])
            category = expense["category"]
            total += amount
            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount

        print(f"\nTotal Expenses: {total}")
        print("Category-wise Breakdown:")
        for cat, amt in category_totals.items():
            print(f"{cat}: {amt}")
        print()
    def __init__(self, filename="data/expenses.json"):
        self.filename = filename
        # Ensure the folder exists
        os.makedirs(os.path.dirname(self.filename), exist_ok=True)
        self.expenses = self.load_expenses()
    
    def add_expense(self, name, amount, category, date=None):
        from datetime import datetime
        date = date or datetime.today().strftime("%Y-%m-%d")
        expense = Expense(name, amount, category, date)
        self.expenses.append(expense.__dict__)
        self.save_expenses()
    
    def save_expenses(self):
        with open(self.filename, "w") as f:
            json.dump(self.expenses, f, indent=4)
    
    def load_expenses(self):
        try:
            with open(self.filename, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return []
    def run(self):
        while True:
            print("\n===== EXPENSE TRACKER =====")
            print("1. Add Expense")
            print("2. View All Expenses")
            print("3. View Expense Summary")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                name = input("Enter expense name: ")

                try:
                    amount = float(input("Enter amount: "))
                    if amount <= 0:
                        print("Amount must be positive.")
                        continue
                except ValueError:
                    print("Invalid amount!")
                    continue

                category = input("Enter category: ")
                self.add_expense(name, amount, category)

            elif choice == "2":
                self.view_expenses()

            elif choice == "3":
                self.view_summary()

            elif choice == "4":
                print("Thank you for using Expense Tracker!")
                break

            else:
                print("Invalid choice!")
            
if __name__ == "__main__":
    tracker = ExpenseTracker()
    tracker.run()