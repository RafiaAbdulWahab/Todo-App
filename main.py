"""
A simple, in-memory, command-line-based Task Manager application.
"""

from typing import List

# In-memory data structure to store tasks, as per constitution.md
tasks: List[str] = []


def show_menu():
    """
    Displays the main menu options to the user.
    """
    print("\n--- Task Manager Menu ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")
    print("-------------------------")


def add_task():
    """
    Prompts the user to enter a task and adds it to the in-memory list.
    """
    task_description = input("Enter the task description: ")
    tasks.append(task_description)
    print(f"Task '{task_description}' added successfully!")


def view_tasks():
    """
    Displays all tasks currently stored in the list.
    """
    print("\n--- Your Tasks ---")
    if not tasks:
        print("No tasks found. Add a task to get started!")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
    print("------------------")


def delete_task():
    """
    Deletes a task by its index number.
    Handles errors for invalid input (non-numeric) and out-of-bounds indices.
    """
    view_tasks()
    if not tasks:
        return  # Nothing to delete

    try:
        task_num_str = input("Enter the number of the task to delete: ")
        task_num = int(task_num_str)

        if 1 <= task_num <= len(tasks):
            # Adjust for 0-based indexing
            removed_task = tasks.pop(task_num - 1)
            print(f"Task '{removed_task}' deleted successfully!")
        else:
            print("Error: Invalid task number. Please enter a number from the list.")
    except ValueError:
        print("Error: Invalid input. Please enter a numeric value for the task number.")
    except IndexError:
        # This case is technically covered by the bounds check, but included for robustness
        print("Error: Task number is out of range.")


def main():
    """
    The main function that runs the application's primary loop.
    """
    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            delete_task()
        elif choice == '4':
            print("Exiting Task Manager. Goodbye!")
            break
        else:
            # This handles any input that is not 1, 2, 3, or 4
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    # The entry point of the application, as per standard Python practice.
    main()
