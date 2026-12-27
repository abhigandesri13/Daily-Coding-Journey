# Integrated mini project

''' Personal Expense Tracker

Build a menu-driven expense tracker 

Requirements: 
The program should allow the user to:
1. Add an expense.
2. Display all expenses.
3. Calculate total expenses.
4. Calculate expenses by category.
5. Search for expenses by category.
6. Exit the program.

Data structure requirement:

Use a list containing dictionaries.
Example:
expenses = [
    {
        "title": "Lunch",
        "category": "Food",
        "amount": 120
    },
    {
        "title": "Bus",
        "category": "Travel",
        "amount": 40
    },
    {
        "title": "Notebook",
        "category": "Education",
        "amount": 80
    }
]

Function requirements:

Create separate functions such as:

def add_expense(expenses, title, category, amount):
    pass
def display_expenses(expenses):
    pass
def calculate_total(expenses):
    pass
def category_total(expenses, category):
    pass

These are function outlines. Complete their logic yourself.

Expected calculations:
For the sample data above:
Total expenses: ₹240
Food: ₹120
Travel: ₹40
Education: ₹80

Important: Make sure the program handles an empty expense list and rejects negative expense amounts. '''

# Personal Expense Tracker


def add_expense(expenses, title, category, amount):

    expense = {
        "title": title,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)

    print("Expense added successfully!")


def display_expenses(expenses):

    if not expenses:
        print("No expenses available.")
        return

    print("\n--- All Expenses ---")

    for i, expense in enumerate(expenses, start=1):

        print(f"\nExpense {i}")
        print("Title:", expense["title"])
        print("Category:", expense["category"])
        print("Amount: Rs.", f"{expense['amount']:.2f}")


def calculate_total(expenses):

    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


def calculate_category_totals(expenses):

    category_totals = {}

    for expense in expenses:

        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount

        else:
            category_totals[category] = amount

    return category_totals


def search_by_category(expenses, category):

    found = False

    print(f"\n--- Expenses in {category} ---")

    for expense in expenses:

        if expense["category"].lower() == category.lower():

            print(
                expense["title"],
                "- Rs.",
                f"{expense['amount']:.2f}"
            )

            found = True

    if not found:
        print("No expenses found in this category.")


def get_amount():

    while True:

        try:
            amount = float(input("Enter expense amount: "))

            if amount < 0:
                print("Amount cannot be negative.")
            else:
                return amount

        except ValueError:
            print("Please enter a valid amount.")


def main():

    expenses = []

    while True:

        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add expense")
        print("2. Display all expenses")
        print("3. Calculate total expenses")
        print("4. Calculate expenses by category")
        print("5. Search expenses by category")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            title = input("Enter expense title: ").strip()
            category = input("Enter category: ").strip()

            if not title or not category:
                print("Title and category cannot be empty.")
                continue

            amount = get_amount()

            add_expense(
                expenses,
                title,
                category,
                amount
            )

        elif choice == "2":

            display_expenses(expenses)

        elif choice == "3":

            total = calculate_total(expenses)

            print("Total expenses: Rs.", f"{total:.2f}")

        elif choice == "4":

            if not expenses:
                print("No expenses available.")

            else:
                totals = calculate_category_totals(expenses)

                print("\n--- Category-wise Expenses ---")

                for category, amount in totals.items():

                    print(
                        category,
                        ": Rs.",
                        f"{amount:.2f}"
                    )

        elif choice == "5":

            category = input(
                "Enter category to search: "
            ).strip()

            if category:
                search_by_category(expenses, category)
            else:
                print("Please enter a category.")

        elif choice == "6":

            print("Thank you for using Expense Tracker!")
            break

        else:

            print("Invalid choice. Please try again.")


main()
