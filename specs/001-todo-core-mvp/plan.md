# Implementation Plan: 001-todo-core-mvp

**Branch**: `001-todo-core-mvp` | **Date**: 2025-12-30 | **Spec**: [specs/001-todo-core-mvp/spec.md](spec.md)
**Input**: Feature specification from `/specs/001-todo-core-mvp/spec.md`

## Summary

The goal is to implement a core Todo MVP as a Python 3.13 console application. The application will manage the full lifecycle of tasks (Add, Update, Complete, Delete, View) in-memory using dataclasses. We will use `rich` for a professional CLI experience and `pytest` for 100% logic coverage.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: `rich`, `pytest`, `ruff`, `black`
**Storage**: In-memory (list of dataclasses)
**Testing**: `pytest` (100% coverage target for logic)
**Target Platform**: Linux/WSL/General CLI
**Project Type**: Single project (CLI tools)
**Performance Goals**: Instant CLI menu transitions, <100ms for all list operations.
**Constraints**: strictly in-memory (no persistence), no database.
**Scale/Scope**: MVP with 5 core commands + menu loop.

## Constitution Check

*GATE: Passed. Architecture follows logic/UI separation and uses specified stack (uv, ruff, black).*

- [x] Python 3.13+ used.
- [x] Logic separate from UI.
- [x] Type hints mandatory.
- [x] Docstrings mandatory.

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-core-mvp/
├── plan.md              # This file
├── spec.md              # Feature specification
└── checklists/
    └── requirements.md  # Spec validation checklist
```

### Source Code (repository root)

```text
src/
├── models.py      # Task dataclass and types
├── logic.py       # TaskRegistry and management logic
├── ui.py          # Rich-based rendering and user input
└── main.py        # CLI menu loop and entry point

tests/
├── unit/
│   ├── test_logic.py
│   └── test_models.py
└── conftest.py
```

**Structure Decision**: Single project layout with clear separation between domain models, business logic, and UI rendering.

## High-Level Architecture

1.  **Models (`models.py`)**: Defines the `Task` dataclass.
2.  **Logic (`logic.py`)**: A `TaskRegistry` class that holds the list of tasks, manages the ID counter, and performs all CRUD operations. This ensures logic can be tested without a terminal context.
3.  **UI (`ui.py`)**: Uses `rich` to render tables and prompt the user for input. It maps user choices to `TaskRegistry` methods.
4.  **Main (`main.py`)**: The orchestration layer. Initializes the registry and runs the main loop.

## Step-by-Step Breakdown

### Phase 1: Foundation
1.  Initialize project dependencies using `uv`.
2.  Create `models.py` with `Task` dataclass.
3.  Implement `TaskRegistry` in `logic.py` with `add_task` and `get_tasks` (P1).

### Phase 2: Logic Layer (P2)
1.  Add `update_task`, `delete_task`, and `toggle_complete` to `TaskRegistry`.
2.  Write full unit tests in `tests/unit/test_logic.py` reaching 100% coverage for registry functions.

### Phase 3: UI Layer
1.  Implement `rich` table rendering for tasks in `ui.py`.
2.  Create interactive prompts for adding/updating tasks.
3.  Add error handling for invalid IDs and empty inputs in the UI layer.

### Phase 4: Integration
1.  Assemble the menu loop in `main.py`.
2.  Perform manual verification of the end-to-end loop.
3.  Final linting/formatting check.

## Potential Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Memory loss on exit | Data is not saved between sessions | Documented as a non-goal for MVP; future work may add persistence ADR. |
| CLI Input Complexity | User might provide complex invalid data | Use `rich.prompt` validation and graceful try/except blocks in `ui.py`. |
| ID Collisions | Rare, but could happen with manual ID sets | Strictly manage IDs via the `TaskRegistry` auto-increment counter; privatize the task list. |

## Next Steps

1. Create ADR for the Tech Stack.
2. Run `/sp.tasks` to generate the task list.
