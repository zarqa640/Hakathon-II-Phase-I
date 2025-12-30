"""User interface for the Todo CLI using Rich library."""

from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich.panel import Panel
from logic import TaskRegistry
from models import Task


console = Console()


def show_welcome() -> None:
    """Display welcome message with rich panel."""
    welcome_text = "[bold cyan]Welcome to Todo CLI[/bold cyan]\n\nManage your tasks efficiently!"
    console.print(Panel(welcome_text, title="📝 Todo App", border_style="cyan"))


def show_exit() -> None:
    """Display exit message."""
    console.print(Panel("[bold green]Goodbye! Stay productive! 👋[/bold green]", border_style="green"))


def render_task_table(tasks: list[Task]) -> None:
    """Render tasks in a formatted table using Rich.

    Args:
        tasks: List of tasks to display
    """
    if not tasks:
        console.print("[yellow]No tasks yet! Add one to get started.[/yellow]")
        return

    table = Table(title="Your Tasks", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Title", style="white")
    table.add_column("Status", justify="center")
    table.add_column("Description", style="dim")

    for task in tasks:
        status = "✓ Complete" if task.is_completed else "○ Pending"
        status_style = "green" if task.is_completed else "yellow"
        table.add_row(
            str(task.id),
            task.title,
            f"[{status_style}]{status}[/{status_style}]",
            task.description or "[dim]—[/dim]",
        )

    console.print(table)


def prompt_add_task(registry: TaskRegistry) -> None:
    """Prompt user to add a new task.

    Args:
        registry: The task registry to add the task to
    """
    console.print("\n[bold cyan]Add New Task[/bold cyan]")
    title = Prompt.ask("Task title")

    if not title.strip():
        console.print("[red]Error: Task title cannot be empty[/red]")
        return

    description = Prompt.ask("Description (optional)", default="")

    try:
        task = registry.add_task(title, description)
        console.print(f"[green]✓ Task #{task.id} added successfully![/green]")
    except ValueError as e:
        console.print(f"[red]Error: {e}[/red]")


def prompt_update_task(registry: TaskRegistry) -> None:
    """Prompt user to update an existing task.

    Args:
        registry: The task registry containing the task
    """
    console.print("\n[bold cyan]Update Task[/bold cyan]")

    try:
        task_id = IntPrompt.ask("Enter task ID to update")
    except ValueError:
        console.print("[red]Error: Invalid ID. Please enter a number.[/red]")
        return

    task = registry.get_task_by_id(task_id)
    if task is None:
        console.print(f"[red]Error: Task with ID {task_id} not found[/red]")
        return

    console.print(f"Current title: [yellow]{task.title}[/yellow]")
    new_title = Prompt.ask("New title (press Enter to keep current)", default=task.title)

    console.print(f"Current description: [yellow]{task.description or '(empty)'}[/yellow]")
    new_description = Prompt.ask(
        "New description (press Enter to keep current)", default=task.description
    )

    try:
        success = registry.update_task(task_id, title=new_title, description=new_description)
        if success:
            console.print(f"[green]✓ Task #{task_id} updated successfully![/green]")
        else:
            console.print(f"[red]Error: Could not update task #{task_id}[/red]")
    except ValueError as e:
        console.print(f"[red]Error: {e}[/red]")


def prompt_delete_task(registry: TaskRegistry) -> None:
    """Prompt user to delete a task.

    Args:
        registry: The task registry containing the task
    """
    console.print("\n[bold cyan]Delete Task[/bold cyan]")

    try:
        task_id = IntPrompt.ask("Enter task ID to delete")
    except ValueError:
        console.print("[red]Error: Invalid ID. Please enter a number.[/red]")
        return

    success = registry.delete_task(task_id)
    if success:
        console.print(f"[green]✓ Task #{task_id} deleted successfully![/green]")
    else:
        console.print(f"[red]Error: Task with ID {task_id} not found[/red]")


def prompt_toggle_complete(registry: TaskRegistry) -> None:
    """Prompt user to toggle task completion status.

    Args:
        registry: The task registry containing the task
    """
    console.print("\n[bold cyan]Toggle Task Completion[/bold cyan]")

    try:
        task_id = IntPrompt.ask("Enter task ID to toggle")
    except ValueError:
        console.print("[red]Error: Invalid ID. Please enter a number.[/red]")
        return

    task = registry.get_task_by_id(task_id)
    if task is None:
        console.print(f"[red]Error: Task with ID {task_id} not found[/red]")
        return

    success = registry.toggle_complete(task_id)
    if success:
        status = "complete" if task.is_completed else "pending"
        console.print(f"[green]✓ Task #{task_id} marked as {status}![/green]")


def show_menu() -> str:
    """Display menu and get user choice.

    Returns:
        The user's menu choice
    """
    console.print("\n[bold]Menu:[/bold]")
    console.print("  [cyan]1[/cyan] - Add task")
    console.print("  [cyan]2[/cyan] - View all tasks")
    console.print("  [cyan]3[/cyan] - Update task")
    console.print("  [cyan]4[/cyan] - Delete task")
    console.print("  [cyan]5[/cyan] - Toggle task completion")
    console.print("  [cyan]6[/cyan] - Exit")

    choice = Prompt.ask("\nYour choice", choices=["1", "2", "3", "4", "5", "6"], default="2")
    return choice
