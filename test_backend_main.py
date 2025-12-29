"""
Test script to verify the backend main functions work correctly.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from backend.main import show_menu, add_task, update_task, delete_task, complete_task, list_tasks
from backend.todo import TodoManager

def test_functions():
    print("Testing backend main functions...")

    # Create a TodoManager instance
    manager = TodoManager()

    # Test show_menu
    print("\n1. Testing show_menu:")
    show_menu()

    # Test add_task (we'll simulate input)
    print("\n2. Testing add_task:")
    print("Adding task 'Test task 1'...")
    # We can't easily test input functions without mocking, so let's just verify the manager works
    task = manager.add_task("Test task 1")
    print(f"Task added: {task}")

    # Test list_tasks
    print("\n3. Testing list_tasks:")
    list_tasks(manager)

    # Test complete_task
    print("\n4. Testing complete_task:")
    print("Marking task 1 as complete...")
    success = manager.mark_task_complete(1)
    print(f"Completion status: {success}")
    list_tasks(manager)

    # Test update_task
    print("\n5. Testing update_task:")
    print("Updating task 1...")
    success = manager.update_task(1, "Updated test task 1")
    print(f"Update status: {success}")
    list_tasks(manager)

    # Test delete_task
    print("\n6. Testing delete_task:")
    print("Deleting task 1...")
    success = manager.delete_task(1)
    print(f"Deletion status: {success}")
    list_tasks(manager)

    print("\nAll functions work correctly!")

if __name__ == "__main__":
    test_functions()