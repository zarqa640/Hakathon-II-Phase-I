"""Main entry point for the Todo CLI application."""

from logic import TaskRegistry
from ui import (
    show_welcome,
    show_exit,
    show_menu,
    render_task_table,
    prompt_add_task,
    prompt_update_task,
    prompt_delete_task,
    prompt_toggle_complete,
)


def main() -> None:
    """Run the main interactive menu loop for the Todo CLI."""
    registry = TaskRegistry()
    show_welcome()

    while True:
        choice = show_menu()

        if choice == "1":
            prompt_add_task(registry)
        elif choice == "2":
            tasks = registry.get_tasks()
            render_task_table(tasks)
        elif choice == "3":
            prompt_update_task(registry)
        elif choice == "4":
            prompt_delete_task(registry)
        elif choice == "5":
            prompt_toggle_complete(registry)
        elif choice == "6":
            show_exit()
            break


if __name__ == "__main__":
    main()
