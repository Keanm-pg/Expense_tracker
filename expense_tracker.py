import os
import time

EXPENSE_FILE = "expenses.txt"
BUDGET_FILE = "total_budget.txt"


def check_or_create_files():
    for filename in (EXPENSE_FILE, BUDGET_FILE):
        if not os.path.exists(filename):
            open(filename, "w").close()


def clear_console(delay=0):
    if delay:
        time.sleep(delay)
    os.system("cls" if os.name == "nt" else "clear")


def add_expense():
    clear_console()

    while True:
        label = input("Enter expense name (e.g., Coffee): ").strip()

        if not label:
            print("Expense name cannot be empty.")
            continue

        try:
            amount = float(input("Enter expense amount: ").strip())

            if amount < 0:
                print("Amount cannot be negative.")
                continue

            with open(EXPENSE_FILE, "a") as file:
                file.write(f"{label}|{amount:.2f}\n")

            print("Expense saved!")

        except ValueError:
            print("Invalid input! Amount must be a number.")
            continue

        ask = input("Do you want to add another one? (yes/no): ").lower().strip()

        if ask != "yes":
            clear_console(1)
            break


def view_expenses():
    clear_console()

    with open(EXPENSE_FILE, "r") as file:
        expenses = [line.strip() for line in file if line.strip()]

    if not expenses:
        print("No expenses recorded yet.")
    else:
        print("----- EXPENSES -----")

        for index, line in enumerate(expenses, start=1):
            parts = line.split("|", 1)

            if len(parts) == 2:
                label, amount = parts
                try:
                    print(f"{index}. {label}: {float(amount):.2f}")
                except ValueError:
                    print(f"{index}. {label}: {amount}")

    input("\nPress Enter to return to the menu...")


def get_total():
    total = 0.0

    with open(EXPENSE_FILE, "r") as file:
        for line in file:
            parts = line.strip().split("|", 1)

            if len(parts) == 2:
                try:
                    total += float(parts[1])
                except ValueError:
                    continue

    return total


def get_budget():
    try:
        with open(BUDGET_FILE, "r") as file:
            budgets = [line.strip() for line in file if line.strip()]

        if not budgets:
            return None

        return float(budgets[-1])

    except (ValueError, FileNotFoundError):
        return None


def calculate_total():
    clear_console()

    total = get_total()
    print(f"Total Expenses: {total:.2f}")

    budget_amount = get_budget()

    if budget_amount is not None:
        remaining = budget_amount - total
        print(f"Budget: {budget_amount:.2f}")
        print(f"Remaining: {remaining:.2f}")

        if remaining < 0:
            print("You are over budget.")

    input("\nPress Enter to return to the menu...")


def set_budget():
    clear_console()

    try:
        amount = float(input("What's your total budget?: ").strip())

        if amount < 0:
            print("Budget cannot be negative.")
        else:
            with open(BUDGET_FILE, "w") as file:
                file.write(f"{amount:.2f}\n")

            print(f"Budget saved: {amount:.2f}")

    except ValueError:
        print("Not a valid number.")

    input("\nPress Enter to return to the menu...")


def exit_program():
    clear_console()
    print("Goodbye!")
    raise SystemExit


def menu():
    while True:
        clear_console()

        print("----- EXPENSE TRACKER -----")
        print("1) Add Expense")
        print("2) View Expenses")
        print("3) View Total")
        print("4) Set Budget")
        print("5) Exit")

        user_input = input("\nChoose an option: ").strip()

        if user_input == "1":
            add_expense()
        elif user_input == "2":
            view_expenses()
        elif user_input == "3":
            calculate_total()
        elif user_input == "4":
            set_budget()
        elif user_input == "5":
            exit_program()
        else:
            print("Invalid option.")
            time.sleep(1)


if __name__ == "__main__":
    check_or_create_files()
    menu()
