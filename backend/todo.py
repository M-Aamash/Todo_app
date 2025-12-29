"""
Todo application backend implementation using Object-Oriented Programming.
This module contains the core logic for managing todo tasks in memory.
"""

from datetime import datetime
from typing import List, Optional
from backend.models.task import Task


class TodoManager:
    """
    Manages a collection of Task objects in memory.

    This class provides methods to perform CRUD operations on tasks
    and manage their states.
    """

    def __init__(self):
        """
        Initialize a new TodoManager instance with an empty task list.
        """
        self._tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, description: str) -> Task:
        """
        Add a new task to the collection.

        Args:
            description (str): Description of the new task

        Returns:
            Task: The newly created Task object
        """
        if not isinstance(description, str) or not description.strip():
            raise ValueError("Task description cannot be empty")

        task = Task(self._next_id, description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if task was deleted, False if not found
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update a task's description by its ID.

        Args:
            task_id (int): ID of the task to update
            new_description (str): New description for the task

        Returns:
            bool: True if task was updated, False if not found
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        if not isinstance(new_description, str) or not new_description.strip():
            raise ValueError("Task description cannot be empty")

        for task in self._tasks:
            if task.id == task_id:
                task.update_description(new_description)
                return True
        return False

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the collection.

        Returns:
            List[Task]: A copy of the list of all tasks
        """
        return self._tasks.copy()

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a specific task by its ID.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete by its ID.

        Args:
            task_id (int): ID of the task to mark as complete

        Returns:
            bool: True if task was marked complete, False if not found
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        task = self.get_task(task_id)
        if task:
            task.mark_complete()
            return True
        return False

    def mark_task_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete by its ID.

        Args:
            task_id (int): ID of the task to mark as incomplete

        Returns:
            bool: True if task was marked incomplete, False if not found
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        task = self.get_task(task_id)
        if task:
            task.mark_incomplete()
            return True
        return False

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            int: The next available ID
        """
        return self._next_id