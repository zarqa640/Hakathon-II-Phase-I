# Todo-CLI Constitution

## Core Principles

### I. Modern Python stack (v3.13+)
Development is locked to Python 3.13+. We use `uv` for lightning-fast dependency management and virtual environments. All models are implemented using `dataclasses` for clean state management.

### II. Type Safety & Quality
Mandatory type hints on all function signatures and variable declarations. We enforce `ruff` for linting and `black` for formatting. Logic is strictly separate from UI (Rich) and Models.

### III. Professional CLI experience
Every user interaction must be beautiful and accessible. We use the `rich` library to render tables, colors, panels, and interactive prompts. Error messages must be human-friendly and constructive.

### IV. In-Memory Reality
The application is strictly in-memory. No database, no local files for persistence. This ensures peak performance and simplifies the design to focus on reactive state management during the session.

### V. Test-Driven Assurance (100% Coverage)
All core logic, models, and UI controllers must have 100% test coverage using `pytest`. No manual implementation is allowed without a corresponding test case. Red-Green-Refactor is the law.

### VI. Documentation as Code
Every class and function MUST have a Google-style docstring. Architecture is documented via ADRs (Architectural Decision Records) and Specs before implementation.

## Technical Constraints

- **Language**: Python 3.13+
- **Tooling**: `uv`, `pytest`, `ruff`, `black`
- **Libraries**: `rich` (required), no external DB drivers.
- **Architectural Pattern**: Model-View-Controller (MVC) or Layered Architecture (Models, Logic, UI).
- **Persistence**: volatile (in-memory only).

## Development Workflow

### 1. Spec-First Development
No code is written without a feature specification (`specs/<feature>/spec.md`) and a task list (`specs/<feature>/tasks.md`).

### 2. Implementation Loop
1. Define types and dataclasses.
2. Write unit tests for the logic layer.
3. Pass tests (Green).
4. Implement the UI layer using Rich.
5. Create Prompt History Record (PHR).

## Governance

- **Supremacy**: This constitution supersedes all individual library READMEs.
- **Verification**: All PRs and commits must pass ruff, black, and have 100% coverage.
- **Evolution**: Amendments require an ADR and a version bump to the constitution.

**Version**: 1.0.0 | **Ratified**: 2025-12-30 | **Last Amended**: 2025-12-30
