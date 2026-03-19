import csv


def load_expenses_from_file(file_path: str) -> list:
    expenses = []
    try:
        with open(file_path, "r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) != 4:
                    continue
                date, category, amount, description = row
                try:
                    expense = {
                        "date": date,
                        "category": category,
                        "amount": float(amount),
                        "description": description,
                    }
                    expenses.append(expense)
                except ValueError:
                    continue
        print(f"Loaded {len(expenses)} expenses from file.")
    except FileNotFoundError:
        print("No existing expense file found. Starting fresh.")
    except Exception as e:
        print(f"Error while loading expenses: {e}")
    return expenses


def save_expenses_to_file(expenses: list, file_path: str) -> None:
    try:
        with open(file_path, "w", newline="") as file:
            writer = csv.writer(file)
            for expense in expenses:
                writer.writerow([
                    expense["date"],
                    expense["category"],
                    expense["amount"],
                    expense["description"],
                ])
        print(f"Expenses saved successfully to {file_path}")
    except Exception as e:
        print(f"Error while saving expenses: {e}")