import os

from app.expense_manager import add_expense, view_expense
from app.budget_manager import set_budget, track_budget
from app.file_manager import load_expenses_from_file, save_expenses_to_file

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def display_menu() -> None:
    print("\n===== Expense Tracker =====")
    print("1. Add expense")
    print("2. View expenses")
    print("3. Track budget")
    print("4. Save expenses")
    print("5. Exit")


def main():
    file_path = os.path.join(BASE_DIR, "data", "expenses.csv")
    expenses = load_expenses_from_file(file_path)

    budget = None
    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expense(expenses)
        elif choice == "3":
            budget = set_budget()
            track_budget(expenses, budget)
        elif choice == "4":
            save_expenses_to_file(expenses, file_path)
        elif choice == "5":
            save_expenses_to_file(expenses, file_path)
            print("Expenses saved. Exiting program.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == '__main__':
    main()