# Todo CLI

An in-memory Python 3.13+ console-based Todo application with a beautiful CLI interface.

## Features

- ✅ Add tasks with title and optional description
- 📋 View all tasks in a formatted table
- ✏️ Update task title or description
- ❌ Delete tasks by ID
- ✓ Toggle task completion status
- 🎨 Professional CLI experience using Rich library

## Requirements

- Python 3.13+
- Dependencies: `rich`, `pytest`, `pytest-cov`

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install rich pytest pytest-cov
   ```

## Usage

Run the interactive CLI:

**Option 1: Using the launcher script (recommended):**
```bash
./run.sh
```

**Option 2: Manual run from src directory:**
```bash
cd src
source ../.venv/bin/activate
python main.py
```

## Running Tests

Run all tests with coverage:

```bash
source .venv/bin/activate
pytest
```

View coverage report:

```bash
pytest --cov=src --cov-report=html
```

## Project Structure

```
src/
├── models.py      # Task dataclass
├── logic.py       # TaskRegistry with CRUD operations
├── ui.py          # Rich-based CLI interface
└── main.py        # Application entry point

tests/
├── conftest.py           # Pytest fixtures
└── unit/
    └── test_logic.py     # Unit tests for logic layer
```

## Architecture

The application follows a layered architecture:

- **Models**: Data structures (Task dataclass)
- **Logic**: Business logic (TaskRegistry)
- **UI**: User interface (Rich-based CLI)
- **Main**: Orchestration layer

All data is stored in-memory and is lost when the application exits.

## Development

This project follows strict code quality standards:

- 100% type hints coverage
- Google-style docstrings for all functions
- 100% test coverage for logic layer
- Black for code formatting
- Ruff for linting

## License

MIT License
