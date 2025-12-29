"""
Demo script for the Todo application CLI.
This script demonstrates the command-line interface functionality.
"""

import sys
from io import StringIO
from cli.interface import TodoCLI


def demo_cli():
    print("=== Todo Application CLI Demo ===\n")

    # Create a CLI instance
    cli = TodoCLI()

    # Simulate command mode operations
    print("1. Adding tasks (command mode):")
    cli.run_command_mode(["add", "Buy groceries"])
    cli.run_command_mode(["add", "Walk the dog"])
    cli.run_command_mode(["add", "Finish project proposal"])

    print("\n2. Listing all tasks:")
    cli.run_command_mode(["list"])

    print("\n3. Marking a task as complete:")
    cli.run_command_mode(["complete", "1"])

    print("\n4. Listing tasks after marking one as complete:")
    cli.run_command_mode(["list"])

    print("\n5. Updating a task:")
    cli.run_command_mode(["update", "2", "Walk the dog and cat"])

    print("\n6. Listing tasks after update:")
    cli.run_command_mode(["list"])

    print("\n7. Deleting a task:")
    cli.run_command_mode(["delete", "3"])

    print("\n8. Final list after deletion:")
    cli.run_command_mode(["list"])

    print("\n9. Marking a task as incomplete:")
    cli.run_command_mode(["incomplete", "1"])

    print("\n10. Final list:")
    cli.run_command_mode(["list"])

    print("\n11. Showing help:")
    cli.run_command_mode(["help"])

    print("\n=== CLI Demo completed ===")


if __name__ == "__main__":
    demo_cli()