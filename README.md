# Python To-Do List CLI

A command-line to-do list manager in Python that supports adding, listing, completing, and deleting tasks with input validation and unit tests.

## Problem
Simple task scripts often break on blank task titles, non-numeric task IDs, or missing IDs. This project provides a modular to-do list manager that validates user input and handles invalid actions cleanly.

## Setup
- Python 3.x installed locally (or a browser-based Python runner such as Programiz).
- No external packages required (uses Python's standard library `dataclasses` and `unittest`).

## Methodology
- Encapsulated task storage and operations (`add_task`, `list_tasks`, `complete_task`, `delete_task`) inside a `TodoList` class using a `Task` dataclass.
- Added input parsing (`parse_task_id`) and a custom `TodoError` exception for empty titles, non-positive/invalid IDs, and missing tasks.
- Kept the interactive `run_cli` loop separate from core logic so business rules can be tested directly in `test_todo.py`.

## Key Findings
- Separating state management (`TodoList`) from CLI prompts (`run_cli`) makes adding, completing, and deleting behavior easy to verify with automated unit tests.
- Explicit validation prevents silent bugs when users enter blank titles or IDs that do not exist.

## How to Run
1. Download or clone the repository.
2. Open a terminal or command prompt inside the project folder.
3. Run the to-do CLI:
   ```bash
   python todo.py
