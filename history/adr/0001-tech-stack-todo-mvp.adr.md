# ADR-001: Tech Stack for Todo MVP

> **Scope**: Core technology choices for the in-memory Todo application.

- **Status:** Accepted
- **Date:** 2025-12-30
- **Feature:** 001-todo-core-mvp
- **Context:** The project requires a fast, clean, and professional Python-based CLI application with no persistent database and a high quality bar (100% tests).

## Decision

We will use the following technology stack:
- **Language**: Python 3.13+ (Modern features and best performance)
- **UI Framework**: `rich` (Professional terminal output, tables, and colors)
- **Dependency Management**: `uv` (Fastest tool for virtualenvs and packages)
- **Storage**: In-memory `list` of `dataclasses` (Simple, fast, aligned with Constitution)
- **Testing**: `pytest` (Industry standard for unit and integration testing)
- **Linting/Formatting**: `ruff` and `black`

## Consequences

### Positive

- **Speed**: `uv` and In-memory storage ensure zero latency and instant developer feedback.
- **Portability**: No external database files make the app easy to run anywhere with Python.
- **Visual Appeal**: `rich` provides an out-of-the-box professional look for a console app.
- **Type Safety**: Dataclasses + Python 3.13 type hints improve maintainability.

### Negative

- **Non-persistent**: Closing the app results in total data loss.
- **Scaling**: In-memory storage is not suitable for millions of tasks (though fine for a Todo MVP).

## Alternatives Considered

- **Alternative 1: SQLite + Click**: Standard but introduces file I/O complexity and extra dependencies not required by the MVP spec.
- **Alternative 2: Plain Arrays + No UI library**: Lowers the visual quality bar and increases manual string formatting work.

## References

- Feature Spec: [specs/001-todo-core-mvp/spec.md](../specs/001-todo-core-mvp/spec.md)
- Implementation Plan: [specs/001-todo-core-mvp/plan.md](../specs/001-todo-core-mvp/plan.md)
- Constitution: [.specify/memory/constitution.md](../.specify/memory/constitution.md)
