"""Data models for the Todo CLI application."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique identifier for the task (auto-increment)
        title: Short description of the task (required)
        description: Detailed description of the task (optional)
        is_completed: Whether the task has been completed
    """

    id: int
    title: str
    description: str
    is_completed: bool = False
