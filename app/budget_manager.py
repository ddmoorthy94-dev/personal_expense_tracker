def set_budget() -> float:
    print("\n--- Set Monthly Budget ---")
    while True:
        try:
            budget = float(input("Enter the total amount you want to budget for the month: ").strip())
            if budget < 0:
                print("Budget cannot be negative. Please try again.")
                continue
            print(f"Monthly budget set to {budget}.")
            return budget
        except ValueError:
            print("Invalid amount. Please enter a number.")


def track_budget(expenses: list, budget: float) -> None:
    print("\n--- Track Budget ---")

    total_expenses = sum(expense.get("amount", 0) for expense in expenses)
    remaining_budget = budget - total_expenses

    print(f"Monthly Budget: {budget}")
    print(f"Total Expenses: {total_expenses}")

    if remaining_budget < 0:
        print("You have exceeded your budget!")
    else:
        print(f"You have {remaining_budget} left for the month.")