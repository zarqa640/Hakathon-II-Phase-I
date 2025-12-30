# Tasks: Basic Todo MVP Features

**Input**: Design documents from `/specs/001-todo-core-mvp/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: 100% logic coverage requested in Constitution and Spec.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- Paths assume single project structure as per plan.py

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize Python project with `uv init` and install dependencies (`rich`, `pytest`)
- [x] T002 [P] Configure `ruff` and `black` in pyproject.toml
- [x] T003 Create directory structure: `src/`, `tests/unit/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create `src/models.py` with the base `Task` dataclass
- [x] T005 Create `src/logic.py` with the `TaskRegistry` class skeleton and auto-increment logic
- [x] T006 Configure `tests/conftest.py` with shared fixtures (e.g., clean registry instance)

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Task Creation & Visibility (Priority: P1) 🎯 MVP

**Goal**: Users can add tasks and see them in a formatted list.

**Independent Test**: Verify by adding 2 tasks via registry and ensuring `rich` table renders correctly.

### Tests for User Story 1

- [x] T007 [P] [US1] Write unit tests for task creation in `tests/unit/test_logic.py`
- [x] T008 [P] [US1] Write unit tests for list retrieval in `tests/unit/test_logic.py`

### Implementation for User Story 1

- [x] T009 [US1] Implement `add_task` and `get_tasks` in `src/logic.py`
- [x] T010 [US1] Implement `render_task_table` in `src/ui.py` using `rich`
- [x] T011 [US1] Implement initial menu loop in `src/main.py` (Add/View commands)
- [x] T012 [US1] Add validation for empty titles in `src/ui.py` or `src/logic.py`

**Checkpoint**: At this point, the app can add and list tasks. This is the MVP.

---

## Phase 4: User Story 2 - Task Lifecycle Management (Priority: P2)

**Goal**: Users can update, complete, and delete tasks by ID.

**Independent Test**: Perform update/complete/delete via menu and verify list reflects changes.

### Tests for User Story 2

- [x] T013 [P] [US2] Write unit tests for `update_task` and `delete_task` in `tests/unit/test_logic.py`
- [x] T014 [P] [US2] Write unit tests for `toggle_complete` in `tests/unit/test_logic.py`

### Implementation for User Story 2

- [x] T015 [US2] Implement `update_task` and `delete_task` in `src/logic.py`
- [x] T016 [US2] Implement `toggle_complete` in `src/logic.py`
- [x] T017 [US2] Add interactive prompts for Update/Delete/Complete in `src/ui.py`
- [x] T018 [US2] Implement input validation for IDs (exists/is-integer) in `src/ui.py`
- [x] T019 [US2] Integrate new commands into the main menu loop in `src/main.py`

**Checkpoint**: All lifecycle operations are functional and tested.

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T020 [P] Add Google-style docstrings to all functions per Constitution
- [x] T021 [P] Run `ruff check` and `black .` to ensure standard compliance
- [x] T022 Final verification: Run all tests with `pytest --cov=src` to verify 100% coverage
- [x] T023 [P] Add a "Welcome" and "Exit" screen using `rich` panels in `src/ui.py`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Phase 1 - BLOCKS all stories.
- **User Stories**: Depend on Phase 2. US1 is priority 1 (MVP).
- **Polish**: Depends on US1 and US2 completion.

### Parallel Opportunities

- T002 and T003 can run in parallel.
- T007 and T008 (US1 Tests) can run in parallel.
- T013 and T014 (US2 Tests) can run in parallel.
- T020 and T023 (UI/Docs polish) can run in parallel.

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Write unit tests for task creation in tests/unit/test_logic.py"
Task: "Write unit tests for list retrieval in tests/unit/test_logic.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 & 2.
2. Complete Phase 3 (US1).
3. **STOP and VALIDATE**: Test basic Add/View loop.

### Incremental Delivery

1. Foundation ready.
2. Add US1 -> Validated MVP.
3. Add US2 -> Full Lifecycle.
4. Polish.
