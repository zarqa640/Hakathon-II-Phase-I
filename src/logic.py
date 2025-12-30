"""Business logic for task management."""

from typing import Optional
from models import Task


class TaskRegistry:
    """Manages the in-memory collection of tasks.

    This class provides CRUD operations for tasks and ensures
    unique auto-incrementing IDs.
    """

    def __init__(self) -> None:
        """Initialize an empty task registry with ID counter starting at 1."""
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task to the registry.

        Args:
            title: The task title (required, non-empty)
            description: Optional detailed description

        Returns:
            The newly created Task

        Raises:
            ValueError: If title is empty
        """
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip(),
            is_completed=False,
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_tasks(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of all tasks (may be empty)
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by its ID.

        Args:
            task_id: The task ID to search for

        Returns:
            The Task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """Update an existing task's title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New title (if provided)
            description: New description (if provided)

        Returns:
            True if task was updated, False if not found

        Raises:
            ValueError: If title is provided but empty
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            task.title = title.strip()

        if description is not None:
            task.description = description.strip()

        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if task was deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        self._tasks.remove(task)
        return True

    def toggle_complete(self, task_id: int) -> bool:
        """Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if task was toggled, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.is_completed = not task.is_completed
        return True
