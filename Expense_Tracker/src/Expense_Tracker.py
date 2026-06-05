import json
import os

DATA_FILE = "/Users/ramasrikaryeleswarapu/Library/Mobile Documents/com~apple~CloudDocs/Assignments_Python_TEN/Assignment_Task_4,5,6/Expense_Tracker/data/expenses.json"


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense():
    expenses = load_expenses()

    title = input("Expense Name: ")
    amount = float(input("Amount: "))

    expense = {
        "title": title,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense Added Successfully!")


def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print("\nExpense List")
    print("-" * 30)

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['title']} - ₹{expense['amount']}"
        )


def delete_expense():
    expenses = load_expenses()

    if not expenses:
        print("No expenses to delete.")
        return

    view_expenses()

    try:
        choice = int(input("Enter expense number to delete: "))

        if 1 <= choice <= len(expenses):
            removed = expenses.pop(choice - 1)
            save_expenses(expenses)

            print(
                f"{removed['title']} deleted successfully."
            )
        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter a valid number.")


def total_spending():
    expenses = load_expenses()

    total = sum(expense["amount"] for expense in expenses)

    print(f"\nTotal Spending: ₹{total}")


def menu():
    while True:
        print("\n====== Expense Tracker ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Total Spending")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            delete_expense()

        elif choice == "4":
            total_spending()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()