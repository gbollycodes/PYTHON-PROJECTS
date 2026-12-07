def display_menu():
    """Display the main menu options."""
    print("\n" + "="*50)
    print("TO-DO LIST MANAGER")
    print("="*50)
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Mark a task as done")
    print("4. Delete a task")
    print("5. View completed tasks")
    print("6. Exit")
    print("="*50)


def add_task(tasks):
    """Add a new task to the to-do list."""
    task = input("\nEnter a new task: ").strip()
    if task:
        tasks.append(task)
        print(f"✓ Task added: {task}")
    else:
        print("Task cannot be empty!")


def view_tasks(tasks):
    """Display all pending tasks."""
    if not tasks:
        print("\nNo pending tasks!")
    else:
        print("\n" + "-"*50)
        print("PENDING TASKS:")
        print("-"*50)
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
        print("-"*50)


def mark_done(tasks, completed):
    """Mark a task as done and move it to completed list."""
    if not tasks:
        print("\nNo pending tasks to mark as done!")
        return
    
    view_tasks(tasks)
    
    try:
        task_num = int(input("\nEnter the task number to mark as done: "))
        if 1 <= task_num <= len(tasks):
            completed_task = tasks.pop(task_num - 1)
            completed.append(completed_task)
            print(f"✓ Task completed: {completed_task}")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number!")


def delete_task(tasks):
    """Delete a task from the to-do list."""
    if not tasks:
        print("\nNo tasks to delete!")
        return
    
    view_tasks(tasks)
    
    try:
        task_num = int(input("\nEnter the task number to delete: "))
        if 1 <= task_num <= len(tasks):
            deleted_task = tasks.pop(task_num - 1)
            print(f"✓ Task deleted: {deleted_task}")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number!")


def view_completed(completed):
    """Display all completed tasks."""
    if not completed:
        print("\nNo completed tasks yet!")
    else:
        print("\n" + "-"*50)
        print("COMPLETED TASKS:")
        print("-"*50)
        for i, task in enumerate(completed, 1):
            print(f"{i}. ✓ {task}")
        print("-"*50)


def main():
    """Main function to run the to-do list manager."""
    tasks = []
    completed = []
    
    print("\n" + "="*50)
    print("Welcome to To-Do List Manager!")
    print("="*50)
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            mark_done(tasks, completed)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            view_completed(completed)
        elif choice == '6':
            print("\nThank you for using To-Do List Manager! Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
