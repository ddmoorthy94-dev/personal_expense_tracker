def add_expense(expenses: list) -> None:
    print("\n--- Add Expense ---")

    date = input("Enter expense date in the format YYYY-MM-DD: ").strip()
    category = input("Enter category of the expense: ").strip()
    amount = float(input("Enter amount spent: ").strip())
    description = input("Enter description of the expense: ").strip()

    expense = {"date": date, "category": category, "amount": amount, "description": description}
    expenses.append(expense)
    print("Expense added successfully.")


def view_expense(expenses: list) -> None:
    print("\n--- View Expenses ---")
    if not expenses:
        print("No expenses added.")
        return

    total = 0.0
    for index, expense in enumerate(expenses, 1):
        if not all(key in expense and expense[key] for key in ("date", "category", "description")):
            print(f"{index}. [Incomplete entry - skipped]")
            continue
        if "amount" not in expense:
            print(f"{index}. [Incomplete entry - skipped]")
            continue

        print(
            f"{index}. Date: {expense['date']}, "
            f"Category: {expense['category']}, "
            f"Amount: {expense['amount']}, "
            f"Description: {expense['description']}"
        )
        total += expense["amount"]

    print(f"\nTotal Expenses: {total}")
