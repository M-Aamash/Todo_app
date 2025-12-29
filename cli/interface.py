"""
Command-line interface for the Todo application.
This module handles user input and output for the todo application.
"""

import sys
from typing import List, Optional
from backend.todo import TodoManager


class TodoCLI:
    """
    Command-line interface for the Todo application.
    Handles user commands and displays output.
    """

    def __init__(self):
        """
        Initialize the CLI interface with a TodoManager.
        """
        self.manager = TodoManager()

    def run_command_mode(self, args: List[str]) -> None:
        """
        Run the application in command mode with provided arguments.

        Args:
            args (List[str]): Command-line arguments
        """
        if len(args) < 1:
            self.show_help()
            return

        command = args[0].lower()

        if command == "add" and len(args) >= 2:
            description = " ".join(args[1:])
            try:
                task = self.manager.add_task(description)
                print(f"Added task: {task}")
            except ValueError as e:
                print(f"Error: {e}")

        elif command == "delete" and len(args) == 2:
            try:
                task_id = int(args[1])
                success = self.manager.delete_task(task_id)
                if success:
                    print(f"Deleted task with ID {task_id}")
                else:
                    print(f"Task with ID {task_id} not found")
            except ValueError:
                print("Error: Invalid task ID. Please provide a number.")

        elif command == "update" and len(args) >= 3:
            try:
                task_id = int(args[1])
                new_description = " ".join(args[2:])
                success = self.manager.update_task(task_id, new_description)
                if success:
                    print(f"Updated task with ID {task_id}")
                else:
                    print(f"Task with ID {task_id} not found")
            except ValueError as e:
                print(f"Error: {e}")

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
                success = self.manager.mark_task_complete(task_id)
                if success:
                    print(f"Marked task with ID {task_id} as complete")
                else:
                    print(f"Task with ID {task_id} not found")
            except ValueError:
                print("Error: Invalid task ID. Please provide a number.")

        elif command == "incomplete" and len(args) == 2:
            try:
                task_id = int(args[1])
                success = self.manager.mark_task_incomplete(task_id)
                if success:
                    print(f"Marked task with ID {task_id} as incomplete")
                else:
                    print(f"Task with ID {task_id} not found")
            except ValueError:
                print("Error: Invalid task ID. Please provide a number.")

        elif command == "help":
            self.show_help()

        elif command == "quit":
            print("Goodbye!")

        else:
            print("Invalid command or insufficient arguments.")
            self.show_help()

    def run_interactive_mode(self) -> None:
        """
        Run the application in interactive mode.
        """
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
                    self.run_command_mode(args)

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break

    def show_help(self) -> None:
        """
        Display help information for the application.
        """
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
        print("\nExample: python main.py add 'Buy groceries'")


def main():
    """
    Main entry point for the application.
    """
    cli = TodoCLI()

    # Check if arguments were provided
    args = sys.argv[1:]

    if len(args) == 0:
        # Run in interactive mode
        cli.run_interactive_mode()
    else:
        # Run in command mode
        cli.run_command_mode(args)


if __name__ == "__main__":
    main()