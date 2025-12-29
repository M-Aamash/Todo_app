"""
Main module for the Todo application backend.
This module contains the CLI functions for interacting with the todo application.
"""

import sys
import os
from typing import Optional

# Add the parent directory to the path to allow imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.todo import TodoManager
from backend.models.task import Task


def show_menu() -> None:
    """
    Display the main menu options to the user.
    """
    print("\n=== Todo Application ===")
    print("1. Add Task")
    print("2. Update Task")
    print("3. Delete Task")
    print("4. Complete Task")
    print("5. List All Tasks")
    print("6. Exit")
    print("========================")


def add_task(manager: TodoManager) -> None:
    """
    Add a new task to the todo list.

    Args:
        manager (TodoManager): The TodoManager instance to use
    """
    description = input("Enter task description: ").strip()

    if not description:
        print("Error: Task description cannot be empty.")
        return

    try:
        task = manager.add_task(description)
        print(f"Task added successfully with ID {task.id}: {task.description}")
    except ValueError as e:
        print(f"Error: {e}")


def update_task(manager: TodoManager) -> None:
    """
    Update an existing task's description.

    Args:
        manager (TodoManager): The TodoManager instance to use
    """
    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return

    description = input("Enter new task description: ").strip()

    if not description:
        print("Error: Task description cannot be empty.")
        return

    try:
        success = manager.update_task(task_id, description)
        if success:
            print(f"Task {task_id} updated successfully.")
        else:
            print(f"Task with ID {task_id} not found.")
    except ValueError as e:
        print(f"Error: {e}")


def delete_task(manager: TodoManager) -> None:
    """
    Delete a task from the todo list.

    Args:
        manager (TodoManager): The TodoManager instance to use
    """
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return

    try:
        success = manager.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully.")
        else:
            print(f"Task with ID {task_id} not found.")
    except ValueError as e:
        print(f"Error: {e}")


def complete_task(manager: TodoManager) -> None:
    """
    Mark a task as complete.

    Args:
        manager (TodoManager): The TodoManager instance to use
    """
    try:
        task_id = int(input("Enter task ID to mark as complete: "))
    except ValueError:
        print("Error: Invalid task ID. Please enter a number.")
        return

    try:
        success = manager.mark_task_complete(task_id)
        if success:
            print(f"Task {task_id} marked as complete.")
        else:
            print(f"Task with ID {task_id} not found.")
    except ValueError as e:
        print(f"Error: {e}")


def list_tasks(manager: TodoManager) -> None:
    """
    List all tasks in the todo list.

    Args:
        manager (TodoManager): The TodoManager instance to use
    """
    tasks = manager.get_all_tasks()

    if not tasks:
        print("\nNo tasks in the list.")
        return

    print("\n--- Todo List ---")
    for task in tasks:
        print(f"ID: {task.id} | {task}")


def main() -> None:
    """
    Main function to run the interactive todo application.
    """
    manager = TodoManager()

    while True:
        show_menu()

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            add_task(manager)
        elif choice == "2":
            update_task(manager)
        elif choice == "3":
            delete_task(manager)
        elif choice == "4":
            complete_task(manager)
        elif choice == "5":
            list_tasks(manager)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()