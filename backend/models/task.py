"""
Task model definition for the Todo application.
This module contains the Task class that represents a single todo item.
"""

from datetime import datetime
from typing import Union


class Task:
    """
    Represents a single todo task with properties and methods to manage its state.

    Attributes:
        id (int): Unique identifier for the task
        description (str): Description of the task
        completed (bool): Completion status of the task
        created_at (datetime): Timestamp when the task was created
        updated_at (datetime): Timestamp when the task was last updated
    """

    def __init__(self, task_id: int, description: str, completed: bool = False):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task
            description (str): Description of the task
            completed (bool): Initial completion status (defaults to False)
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        if not isinstance(description, str) or not description.strip():
            raise ValueError("Task description cannot be empty")

        self.id = task_id
        self.description = description.strip()
        self.completed = completed
        self.created_at = datetime.now()
        self.updated_at = datetime.now()

    def __str__(self) -> str:
        """
        Return a string representation of the task.

        Returns:
            str: Formatted string representation of the task
        """
        status = "X" if self.completed else " "
        return f"[{status}] {self.id}: {self.description} (Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')})"

    def __repr__(self) -> str:
        """
        Return a detailed string representation of the task.

        Returns:
            str: Detailed string representation of the task
        """
        return f"Task(id={self.id}, description='{self.description}', completed={self.completed}, created_at={self.created_at}, updated_at={self.updated_at})"

    def mark_complete(self) -> None:
        """
        Mark the task as completed and update the timestamp.
        """
        self.completed = True
        self.updated_at = datetime.now()

    def mark_incomplete(self) -> None:
        """
        Mark the task as incomplete and update the timestamp.
        """
        self.completed = False
        self.updated_at = datetime.now()

    def update_description(self, new_description: str) -> None:
        """
        Update the task description and update the timestamp.

        Args:
            new_description (str): New description for the task
        """
        if not isinstance(new_description, str) or not new_description.strip():
            raise ValueError("Task description cannot be empty")

        self.description = new_description.strip()
        self.updated_at = datetime.now()