#!/usr/bin/env python3
"""
Demo script for the Todo Application
This script demonstrates all the core functionality of the todo application in a single run.
"""

from todo_app import TodoApp


def demo():
    print("=== Todo Application Demo ===\n")

    # Create a new app instance
    app = TodoApp()

    # Add some tasks
    print("1. Adding tasks:")
    app.command_mode(["add", "Buy groceries"])
    app.command_mode(["add", "Walk the dog"])
    app.command_mode(["add", "Finish project proposal"])

    print("\n2. Listing all tasks:")
    app.command_mode(["list"])

    print("\n3. Marking a task as complete:")
    app.command_mode(["complete", "1"])

    print("\n4. Listing tasks after marking one as complete:")
    app.command_mode(["list"])

    print("\n5. Updating a task:")
    app.command_mode(["update", "2", "Walk the dog and cat"])

    print("\n6. Listing tasks after update:")
    app.command_mode(["list"])

    print("\n7. Deleting a task:")
    app.command_mode(["delete", "3"])

    print("\n8. Final list after deletion:")
    app.command_mode(["list"])

    print("\n9. Marking a task as incomplete:")
    app.command_mode(["incomplete", "1"])

    print("\n10. Final list:")
    app.command_mode(["list"])

    print("\n=== Demo completed ===")


if __name__ == "__main__":
    demo()