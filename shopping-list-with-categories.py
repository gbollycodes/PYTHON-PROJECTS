def display_menu():
    """Display the main menu options."""
    print("\n" + "="*60)
    print("SHOPPING LIST MANAGER")
    print("="*60)
    print("1. Add an item")
    print("2. Remove an item")
    print("3. View all items")
    print("4. View items by category")
    print("5. Calculate total cost")
    print("6. Clear category")
    print("7. Exit")
    print("="*60)


def add_item(shopping_list):
    """Add a new item to the shopping list."""
    print("\nAvailable categories: Groceries, Electronics, Clothing, Home, Health & Beauty")
    category = input("Enter category: ").strip().title()
    
    if not category:
        print("Category cannot be empty!")
        return
    
    item_name = input("Enter item name: ").strip()
    if not item_name:
        print("Item name cannot be empty!")
        return
    
    try:
        price = float(input("Enter price (or 0 for no price): $").strip())
    except ValueError:
        print("Invalid price! Setting price to 0.")
        price = 0
    
    if category not in shopping_list:
        shopping_list[category] = []
    
    shopping_list[category].append({
        "name": item_name,
        "price": price
    })
    
    print(f"✓ Added '{item_name}' to {category}")


def remove_item(shopping_list):
    """Remove an item from the shopping list."""
    if not shopping_list:
        print("\nShopping list is empty!")
        return
    
    view_all_items(shopping_list)
    
    category = input("\nEnter category to remove from: ").strip().title()
    
    if category not in shopping_list:
        print(f"Category '{category}' not found!")
        return
    
    if not shopping_list[category]:
        print(f"No items in {category}!")
        return
    
    print(f"\nItems in {category}:")
    for i, item in enumerate(shopping_list[category], 1):
        price_str = f" - ${item['price']:.2f}" if item['price'] > 0 else ""
        print(f"{i}. {item['name']}{price_str}")
    
    try:
        item_num = int(input(f"Enter item number to remove (1-{len(shopping_list[category])}): "))
        if 1 <= item_num <= len(shopping_list[category]):
            removed_item = shopping_list[category].pop(item_num - 1)
            print(f"✓ Removed '{removed_item['name']}' from {category}")
            
            if not shopping_list[category]:
                del shopping_list[category]
        else:
            print("Invalid item number!")
    except ValueError:
        print("Please enter a valid number!")


def view_all_items(shopping_list):
    """Display all items organized by category."""
    if not shopping_list:
        print("\nShopping list is empty!")
        return
    
    print("\n" + "-"*60)
    print("FULL SHOPPING LIST")
    print("-"*60)
    
    for category in sorted(shopping_list.keys()):
        items = shopping_list[category]
        if items:
            print(f"\n{category.upper()}:")
            for i, item in enumerate(items, 1):
                price_str = f" - ${item['price']:.2f}" if item['price'] > 0 else ""
                print(f"  {i}. {item['name']}{price_str}")
    
    print("\n" + "-"*60)


def view_by_category(shopping_list):
    """View items for a specific category."""
    if not shopping_list:
        print("\nShopping list is empty!")
        return
    
    print("\nAvailable categories:")
    for category in sorted(shopping_list.keys()):
        print(f"  - {category}")
    
    category = input("\nEnter category to view: ").strip().title()
    
    if category not in shopping_list:
        print(f"Category '{category}' not found!")
        return
    
    items = shopping_list[category]
    
    if not items:
        print(f"No items in {category}!")
        return
    
    print(f"\n{category.upper()}:")
    print("-"*60)
    total = 0
    for i, item in enumerate(items, 1):
        price_str = f" - ${item['price']:.2f}" if item['price'] > 0 else " - (No price)"
        print(f"{i}. {item['name']}{price_str}")
        total += item['price']
    
    if total > 0:
        print(f"\nCategory Total: ${total:.2f}")
    print("-"*60)


def calculate_total(shopping_list):
    """Calculate and display total cost by category and overall."""
    if not shopping_list:
        print("\nShopping list is empty!")
        return
    
    print("\n" + "-"*60)
    print("COST BREAKDOWN")
    print("-"*60)
    
    grand_total = 0
    
    for category in sorted(shopping_list.keys()):
        category_total = sum(item['price'] for item in shopping_list[category])
        if category_total > 0:
            print(f"{category}: ${category_total:.2f}")
            grand_total += category_total
    
    print("-"*60)
    print(f"GRAND TOTAL: ${grand_total:.2f}")
    print("-"*60)


def clear_category(shopping_list):
    """Clear all items from a specific category."""
    if not shopping_list:
        print("\nShopping list is empty!")
        return
    
    print("\nAvailable categories:")
    for category in sorted(shopping_list.keys()):
        print(f"  - {category}")
    
    category = input("\nEnter category to clear: ").strip().title()
    
    if category not in shopping_list:
        print(f"Category '{category}' not found!")
        return
    
    confirm = input(f"Are you sure you want to clear all items in {category}? (yes/no): ").strip().lower()
    if confirm in ['yes', 'y']:
        del shopping_list[category]
        print(f"✓ Cleared all items from {category}")
    else:
        print("Action cancelled.")


def main():
    """Main function to run the shopping list manager."""
    shopping_list = {
        "Groceries": [
            {"name": "Milk", "price": 3.50},
            {"name": "Bread", "price": 2.50}
        ],
        "Electronics": []
    }
    
    print("\n" + "="*60)
    print("Welcome to Shopping List Manager!")
    print("="*60)
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == '1':
            add_item(shopping_list)
        elif choice == '2':
            remove_item(shopping_list)
        elif choice == '3':
            view_all_items(shopping_list)
        elif choice == '4':
            view_by_category(shopping_list)
        elif choice == '5':
            calculate_total(shopping_list)
        elif choice == '6':
            clear_category(shopping_list)
        elif choice == '7':
            print("\nThank you for using Shopping List Manager! Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
