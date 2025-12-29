#!/usr/bin/env python3
"""
Command-line Todo Application
An in-memory todo application that demonstrates clean, spec-driven Python development.
"""

import sys
from typing import List, Optional


class Task:
    """Represents a single todo task."""

    def __init__(self, id: int, description: str, completed: bool = False):
        self.id = id
        self.description = description
        self.completed = completed

    def __str__(self) -> str:
        status = "X" if self.completed else " "
        return f"[{status}] {self.id}: {self.description}"

    def __repr__(self) -> str:
        return f"Task(id={self.id}, description='{self.description}', completed={self.completed})"


class TodoManager:
    """Manages the collection of tasks in memory."""

    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, description: str) -> Task:
        """Add a new task to the todo list."""
        task = Task(self.next_id, description, False)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID. Returns True if successful, False if not found."""
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False

    def update_task(self, task_id: int, new_description: str) -> bool:
        """Update a task's description by its ID. Returns True if successful, False if not found."""
        for task in self.tasks:
            if task.id == task_id:
                task.description = new_description
                return True
        return False

    def get_all_tasks(self) -> List[Task]:
        """Return all tasks in the todo list."""
        return self.tasks.copy()

    def mark_task_complete(self, task_id: int) -> bool:
        """Mark a task as complete by its ID. Returns True if successful, False if not found."""
        for task in self.tasks:
            if task.id == task_id:
                task.completed = True
                return True
        return False

    def mark_task_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete by its ID. Returns True if successful, False if not found."""
        for task in self.tasks:
            if task.id == task_id:
                task.completed = False
                return True
        return False


class TodoApp:
    """Main application class that handles command-line interface."""

    def __init__(self):
        self.manager = TodoManager()

    def show_help(self):
        """Display help information for the application."""
        print("\nCommand-line Todo Application")
        print("Commands:")
        print("  add <description>           - Add a new task")
        print("  delete <id>                 - Delete a task by ID")
        print("  update <id> <description>   - Update a task's description")
        print("  list                        - View all tasks")
        print("  complete <id>               - Mark a task as complete")
        print("  incomplete <id>             - Mark a task as incomplete")
        print("  help                        - Show this help message")
        print("  quit                        - Exit the application")
        print("\nExample: python todo_app.py add 'Buy groceries'")

    def run(self, args: Optional[List[str]] = None):
        """Run the application with the given arguments."""
        if args is None:
            args = sys.argv[1:]

        if len(args) == 0:
            self.interactive_mode()
        else:
            self.command_mode(args)

    def command_mode(self, args: List[str]):
        """Handle command-line arguments."""
        if len(args) < 1:
            self.show_help()
            return

        command = args[0].lower()

        if command == "add" and len(args) >= 2:
            description = " ".join(args[1:])
            task = self.manager.add_task(description)
            print(f"Added task: {task}")

        elif command == "delete" and len(args) == 2:
            try:
                task_id = int(args[1])
                if self.manager.delete_task(task_id):
                    print(f"Deleted task with ID {task_id}")
                else:
                    print(f"Task with ID {task_id} not found")
            except ValueError:
                print("Invalid task ID. Please provide a number.")

        elif command == "update" and len(args) >= 3:
            try:
                task_id = int(args[1])
                new_description = " ".join(args[2:])
                if self.manager.update_task(task_id, new_description):
                    print(f"Updated task with ID {task_id}")
                else:
                    print(f"Task with ID {task_id} not found")
            except ValueError:
                print("Invalid task ID. Please provide a number.")

        elif command == "list":
            tasks = self.manager.get_all_tasks()
            if tasks:
                print("\nTodo List:")
                for task in tasks:
                    print(f"  {task}")
            else:
                print("No tasks in the list.")

        elif command == "complete" and len(args) == 2:
            try:
                task_id = int(args[1])
                if self.manager.mark_task_complete(task_id):
                    print(f"Marked task with ID {task_id} as complete")
                else:
                    print(f"Task with ID {task_id} not found")
            except ValueError:
                print("Invalid task ID. Please provide a number.")

        elif command == "incomplete" and len(args) == 2:
            try:
                task_id = int(args[1])
                if self.manager.mark_task_incomplete(task_id):
                    print(f"Marked task with ID {task_id} as incomplete")
                else:
                    print(f"Task with ID {task_id} not found")
            except ValueError:
                print("Invalid task ID. Please provide a number.")

        elif command == "help":
            self.show_help()

        elif command == "quit":
            print("Goodbye!")

        else:
            print("Invalid command or insufficient arguments.")
            self.show_help()

    def interactive_mode(self):
        """Run the application in interactive mode."""
        print("Welcome to the Command-line Todo Application!")
        print("Type 'help' for available commands or 'quit' to exit.")

        while True:
            try:
                user_input = input("\ntodo> ").strip()
                if not user_input:
                    continue

                args = user_input.split()
                command = args[0].lower()

                if command == "quit":
                    print("Goodbye!")
                    break
                elif command == "help":
                    self.show_help()
                else:
                    # For interactive mode, we'll temporarily modify sys.argv to simulate command mode
                    self.command_mode(args)

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break


def main():
    """Main entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()