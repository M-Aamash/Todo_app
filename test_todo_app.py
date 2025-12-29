#!/usr/bin/env python3
"""
Test script for the Todo Application
This script tests all the core functionality of the todo application.
"""

import sys
import os
# Add the current directory to the path so we can import todo_app
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from todo_app import TodoManager, Task


def test_add_task():
    """Test adding a task."""
    print("Testing add_task...")
    manager = TodoManager()
    task = manager.add_task("Test task")

    assert len(manager.tasks) == 1
    assert task.id == 1
    assert task.description == "Test task"
    assert task.completed == False
    print("PASS: add_task test passed")


def test_delete_task():
    """Test deleting a task."""
    print("Testing delete_task...")
    manager = TodoManager()
    task1 = manager.add_task("Task 1")
    task2 = manager.add_task("Task 2")

    # Delete the first task
    result = manager.delete_task(1)
    assert result == True
    assert len(manager.tasks) == 1
    assert manager.tasks[0].id == 2

    # Try to delete a non-existent task
    result = manager.delete_task(99)
    assert result == False
    print("PASS: delete_task test passed")


def test_update_task():
    """Test updating a task."""
    print("Testing update_task...")
    manager = TodoManager()
    task = manager.add_task("Original task")

    # Update the task
    result = manager.update_task(1, "Updated task")
    assert result == True
    assert manager.tasks[0].description == "Updated task"

    # Try to update a non-existent task
    result = manager.update_task(99, "Non-existent task")
    assert result == False
    print("PASS: update_task test passed")


def test_get_all_tasks():
    """Test getting all tasks."""
    print("Testing get_all_tasks...")
    manager = TodoManager()
    task1 = manager.add_task("Task 1")
    task2 = manager.add_task("Task 2")

    tasks = manager.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[1].id == 2
    print("PASS: get_all_tasks test passed")


def test_mark_task_complete():
    """Test marking a task as complete."""
    print("Testing mark_task_complete...")
    manager = TodoManager()
    task = manager.add_task("Test task")

    # Mark as complete
    result = manager.mark_task_complete(1)
    assert result == True
    assert manager.tasks[0].completed == True

    # Try to mark a non-existent task
    result = manager.mark_task_complete(99)
    assert result == False
    print("PASS: mark_task_complete test passed")


def test_mark_task_incomplete():
    """Test marking a task as incomplete."""
    print("Testing mark_task_incomplete...")
    manager = TodoManager()
    task = manager.add_task("Test task")

    # First mark as complete
    manager.mark_task_complete(1)
    assert manager.tasks[0].completed == True

    # Then mark as incomplete
    result = manager.mark_task_incomplete(1)
    assert result == True
    assert manager.tasks[0].completed == False

    # Try to mark a non-existent task
    result = manager.mark_task_incomplete(99)
    assert result == False
    print("PASS: mark_task_incomplete test passed")


def test_task_string_representation():
    """Test the string representation of tasks."""
    print("Testing task string representation...")
    task_completed = Task(1, "Completed task", True)
    task_incomplete = Task(2, "Incomplete task", False)

    assert str(task_completed) == "[X] 1: Completed task"
    assert str(task_incomplete) == "[ ] 2: Incomplete task"
    print("PASS: task string representation test passed")


def run_all_tests():
    """Run all tests."""
    print("Running all tests...\n")

    test_add_task()
    test_delete_task()
    test_update_task()
    test_get_all_tasks()
    test_mark_task_complete()
    test_mark_task_incomplete()
    test_task_string_representation()

    print("\nAll tests passed!")


if __name__ == "__main__":
    run_all_tests()