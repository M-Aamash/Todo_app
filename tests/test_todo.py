"""
Test suite for the Todo application backend.
This module tests the Task and TodoManager classes.
"""

import unittest
from datetime import datetime
from backend.todo import TodoManager
from backend.models.task import Task


class TestTask(unittest.TestCase):
    """Test cases for the Task class."""

    def test_task_creation(self):
        """Test creating a new task."""
        task = Task(1, "Test task")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.description, "Test task")
        self.assertFalse(task.completed)
        self.assertIsInstance(task.created_at, datetime)
        self.assertIsInstance(task.updated_at, datetime)

    def test_task_creation_with_completion_status(self):
        """Test creating a task with initial completion status."""
        task = Task(1, "Test task", completed=True)
        self.assertTrue(task.completed)

    def test_task_creation_validation(self):
        """Test validation in task creation."""
        with self.assertRaises(ValueError):
            Task(0, "Test task")  # Invalid ID

        with self.assertRaises(ValueError):
            Task(-1, "Test task")  # Invalid ID

        with self.assertRaises(ValueError):
            Task(1, "")  # Empty description

        with self.assertRaises(ValueError):
            Task(1, "   ")  # Whitespace-only description

    def test_mark_complete(self):
        """Test marking a task as complete."""
        task = Task(1, "Test task")
        self.assertFalse(task.completed)

        task.mark_complete()
        self.assertTrue(task.completed)

    def test_mark_incomplete(self):
        """Test marking a task as incomplete."""
        task = Task(1, "Test task", completed=True)
        self.assertTrue(task.completed)

        task.mark_incomplete()
        self.assertFalse(task.completed)

    def test_update_description(self):
        """Test updating a task's description."""
        task = Task(1, "Original description")
        self.assertEqual(task.description, "Original description")

        task.update_description("New description")
        self.assertEqual(task.description, "New description")

    def test_update_description_validation(self):
        """Test validation when updating description."""
        task = Task(1, "Original description")

        with self.assertRaises(ValueError):
            task.update_description("")

        with self.assertRaises(ValueError):
            task.update_description("   ")

    def test_task_string_representation(self):
        """Test string representation of a task."""
        task = Task(1, "Test task")
        expected = f"[ ] 1: Test task (Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')})"
        self.assertEqual(str(task), expected)

        task.mark_complete()
        expected = f"[X] 1: Test task (Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')})"
        self.assertEqual(str(task), expected)


class TestTodoManager(unittest.TestCase):
    """Test cases for the TodoManager class."""

    def setUp(self):
        """Set up a fresh TodoManager for each test."""
        self.manager = TodoManager()

    def test_add_task(self):
        """Test adding a task."""
        task = self.manager.add_task("Test task")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.description, "Test task")
        self.assertFalse(task.completed)

        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, 1)

    def test_add_task_validation(self):
        """Test validation when adding a task."""
        with self.assertRaises(ValueError):
            self.manager.add_task("")

        with self.assertRaises(ValueError):
            self.manager.add_task("   ")

    def test_delete_task(self):
        """Test deleting a task."""
        task = self.manager.add_task("Test task")
        self.assertEqual(len(self.manager.get_all_tasks()), 1)

        result = self.manager.delete_task(task.id)
        self.assertTrue(result)
        self.assertEqual(len(self.manager.get_all_tasks()), 0)

    def test_delete_nonexistent_task(self):
        """Test deleting a non-existent task."""
        result = self.manager.delete_task(99)
        self.assertFalse(result)

    def test_delete_task_validation(self):
        """Test validation when deleting a task."""
        with self.assertRaises(ValueError):
            self.manager.delete_task(0)

        with self.assertRaises(ValueError):
            self.manager.delete_task(-1)

    def test_update_task(self):
        """Test updating a task."""
        task = self.manager.add_task("Original description")

        result = self.manager.update_task(task.id, "New description")
        self.assertTrue(result)
        self.assertEqual(task.description, "New description")

    def test_update_nonexistent_task(self):
        """Test updating a non-existent task."""
        result = self.manager.update_task(99, "New description")
        self.assertFalse(result)

    def test_update_task_validation(self):
        """Test validation when updating a task."""
        with self.assertRaises(ValueError):
            self.manager.update_task(0, "New description")

        with self.assertRaises(ValueError):
            self.manager.update_task(-1, "New description")

        with self.assertRaises(ValueError):
            self.manager.update_task(1, "")

        with self.assertRaises(ValueError):
            self.manager.update_task(1, "   ")

    def test_get_all_tasks(self):
        """Test getting all tasks."""
        task1 = self.manager.add_task("Task 1")
        task2 = self.manager.add_task("Task 2")

        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertIn(task1, tasks)
        self.assertIn(task2, tasks)

    def test_get_task(self):
        """Test getting a specific task."""
        task = self.manager.add_task("Test task")

        retrieved_task = self.manager.get_task(task.id)
        self.assertEqual(retrieved_task, task)

    def test_get_nonexistent_task(self):
        """Test getting a non-existent task."""
        result = self.manager.get_task(99)
        self.assertIsNone(result)

    def test_get_task_validation(self):
        """Test validation when getting a task."""
        with self.assertRaises(ValueError):
            self.manager.get_task(0)

        with self.assertRaises(ValueError):
            self.manager.get_task(-1)

    def test_mark_task_complete(self):
        """Test marking a task as complete."""
        task = self.manager.add_task("Test task")
        self.assertFalse(task.completed)

        result = self.manager.mark_task_complete(task.id)
        self.assertTrue(result)
        self.assertTrue(task.completed)

    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete."""
        task = self.manager.add_task("Test task")
        task.mark_complete()  # First mark as complete
        self.assertTrue(task.completed)

        result = self.manager.mark_task_incomplete(task.id)
        self.assertTrue(result)
        self.assertFalse(task.completed)

    def test_mark_nonexistent_task(self):
        """Test marking a non-existent task."""
        result = self.manager.mark_task_complete(99)
        self.assertFalse(result)

        result = self.manager.mark_task_incomplete(99)
        self.assertFalse(result)

    def test_mark_task_validation(self):
        """Test validation when marking a task."""
        with self.assertRaises(ValueError):
            self.manager.mark_task_complete(0)

        with self.assertRaises(ValueError):
            self.manager.mark_task_complete(-1)

        with self.assertRaises(ValueError):
            self.manager.mark_task_incomplete(0)

        with self.assertRaises(ValueError):
            self.manager.mark_task_incomplete(-1)

    def test_next_id(self):
        """Test getting the next available ID."""
        self.assertEqual(self.manager.get_next_id(), 1)

        self.manager.add_task("Task 1")
        self.assertEqual(self.manager.get_next_id(), 2)

        self.manager.add_task("Task 2")
        self.assertEqual(self.manager.get_next_id(), 3)


if __name__ == "__main__":
    unittest.main()