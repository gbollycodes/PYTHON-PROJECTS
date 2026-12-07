from datetime import datetime


def display_menu():
    """Display the main menu options."""
    print("\n" + "="*60)
    print("EXPENSE TRACKER")
    print("="*60)
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. View total spent")
    print("4. View spending by category")
    print("5. View expenses by category")
    print("6. Delete an expense")
    print("7. Exit")
    print("="*60)


def add_expense(expenses):
    """Add a new expense to the tracker."""
    print("\nAdd a New Expense")
    print("-"*60)
    
    try:
        amount = float(input("Enter amount ($): ").strip())
        if amount <= 0:
            print("Amount must be greater than 0!")
            return
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return
    
    category = input("Enter category (e.g., Food, Transport, Entertainment, Utilities): ").strip()
    if not category:
        print("Category cannot be empty!")
        return
    
    description = input("Enter description (optional): ").strip()
    
    expense = {
        "amount": amount,
        "category": category,
        "description": description if description else "No description",
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    
    expenses.append(expense)
    print(f"✓ Expense of ${amount:.2f} added to {category}!")


def view_all_expenses(expenses):
    """Display all expenses with details."""
    if not expenses:
        print("\nNo expenses recorded!")
        return
    
    print("\n" + "-"*60)
    print("ALL EXPENSES")
    print("-"*60)
    print(f"{'Date':<17} {'Category':<15} {'Amount':<10} {'Description':<20}")
    print("-"*60)
    
    for expense in expenses:
        print(f"{expense['date']:<17} {expense['category']:<15} ${expense['amount']:<9.2f} {expense['description']:<20}")
    
    print("-"*60)
    print(f"Total entries: {len(expenses)}")


def view_total_spent(expenses):
    """Calculate and display total amount spent."""
    if not expenses:
        print("\nNo expenses recorded!")
        return
    
    total = sum(expense['amount'] for expense in expenses)
    
    print("\n" + "-"*60)
    print(f"TOTAL SPENT: ${total:.2f}")
    print("-"*60)


def view_spending_by_category(expenses):
    """Display spending breakdown by category."""
    if not expenses:
        print("\nNo expenses recorded!")
        return
    
    category_spending = {}
    
    for expense in expenses:
        category = expense['category']
        if category not in category_spending:
            category_spending[category] = 0
        category_spending[category] += expense['amount']
    
    print("\n" + "-"*60)
    print("SPENDING BY CATEGORY")
    print("-"*60)
    print(f"{'Category':<20} {'Amount':<15} {'Percentage':<15}")
    print("-"*60)
    
    total = sum(category_spending.values())
    
    for category in sorted(category_spending.keys()):
        amount = category_spending[category]
        percentage = (amount / total) * 100 if total > 0 else 0
        print(f"{category:<20} ${amount:<14.2f} {percentage:<14.1f}%")
    
    print("-"*60)
    print(f"{'TOTAL':<20} ${total:<14.2f} {'100.0%':<14}")
    print("-"*60)


def view_expenses_by_category(expenses):
    """View all expenses for a specific category."""
    if not expenses:
        print("\nNo expenses recorded!")
        return
    
    categories = sorted(set(expense['category'] for expense in expenses))
    
    print("\nAvailable categories:")
    for i, category in enumerate(categories, 1):
        total = sum(e['amount'] for e in expenses if e['category'] == category)
        print(f"  {i}. {category} (${total:.2f})")
    
    category = input("\nEnter category to view: ").strip()
    
    category_expenses = [e for e in expenses if e['category'].lower() == category.lower()]
    
    if not category_expenses:
        print(f"No expenses found in category '{category}'!")
        return
    
    print(f"\n" + "-"*60)
    print(f"EXPENSES IN {category.upper()}")
    print("-"*60)
    print(f"{'Date':<17} {'Amount':<10} {'Description':<30}")
    print("-"*60)
    
    total = 0
    for expense in category_expenses:
        print(f"{expense['date']:<17} ${expense['amount']:<9.2f} {expense['description']:<30}")
        total += expense['amount']
    
    print("-"*60)
    print(f"Category Total: ${total:.2f}")
    print("-"*60)


def delete_expense(expenses):
    """Delete an expense from the tracker."""
    if not expenses:
        print("\nNo expenses to delete!")
        return
    
    view_all_expenses(expenses)
    
    try:
        index = int(input("\nEnter the line number of the expense to delete (1-based): "))
        if 1 <= index <= len(expenses):
            deleted = expenses.pop(index - 1)
            print(f"✓ Deleted: ${deleted['amount']:.2f} - {deleted['category']} ({deleted['description']})")
        else:
            print(f"Invalid number! Please enter between 1 and {len(expenses)}.")
    except ValueError:
        print("Please enter a valid number!")


def main():
    """Main function to run the expense tracker."""
    expenses = [
        {"amount": 12.50, "category": "Food", "description": "Lunch", "date": "2026-06-18 12:30"},
        {"amount": 50.00, "category": "Transport", "description": "Gas", "date": "2026-06-18 14:15"},
        {"amount": 25.99, "category": "Entertainment", "description": "Movie ticket", "date": "2026-06-17 19:00"}
    ]
    
    print("\n" + "="*60)
    print("Welcome to Expense Tracker!")
    print("="*60)
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_all_expenses(expenses)
        elif choice == '3':
            view_total_spent(expenses)
        elif choice == '4':
            view_spending_by_category(expenses)
        elif choice == '5':
            view_expenses_by_category(expenses)
        elif choice == '6':
            delete_expense(expenses)
        elif choice == '7':
            print("\nThank you for using Expense Tracker! Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
    
    
    