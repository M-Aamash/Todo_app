"""
Demo script for the Todo application backend.
This script demonstrates the functionality of the backend classes.
"""

from backend.todo import TodoManager
from backend.models.task import Task


def demo():
    print("=== Todo Application Backend Demo ===\n")

    # Create a TodoManager instance
    manager = TodoManager()

    # Add some tasks
    print("1. Adding tasks:")
    task1 = manager.add_task("Buy groceries")
    print(f"   Added: {task1}")

    task2 = manager.add_task("Walk the dog")
    print(f"   Added: {task2}")

    task3 = manager.add_task("Finish project proposal")
    print(f"   Added: {task3}")

    # List all tasks
    print("\n2. All tasks:")
    for task in manager.get_all_tasks():
        print(f"   {task}")

    # Mark a task as complete
    print(f"\n3. Marking task {task1.id} as complete:")
    success = manager.mark_task_complete(task1.id)
    print(f"   Success: {success}")
    print(f"   Updated task: {task1}")

    # Update a task
    print(f"\n4. Updating task {task2.id}:")
    success = manager.update_task(task2.id, "Walk the dog and cat")
    print(f"   Success: {success}")
    print(f"   Updated task: {task2}")

    # Delete a task
    print(f"\n5. Deleting task {task3.id}:")
    success = manager.delete_task(task3.id)
    print(f"   Success: {success}")

    # List all tasks after modifications
    print("\n6. All tasks after modifications:")
    for task in manager.get_all_tasks():
        print(f"   {task}")

    # Mark a task as incomplete
    print(f"\n7. Marking task {task1.id} as incomplete:")
    success = manager.mark_task_incomplete(task1.id)
    print(f"   Success: {success}")
    print(f"   Updated task: {task1}")

    print("\n=== Demo completed ===")


if __name__ == "__main__":
    demo()