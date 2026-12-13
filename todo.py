"""Core to-do list logic plus an interactive CLI runner."""

from dataclasses import dataclass


class TodoError(Exception):
    """Raised for invalid to-do operations or user input."""


@dataclass
class Task:
    task_id: int
    title: str
    completed: bool = False


class TodoList:
    """In-memory to-do list manager with clear validation."""

    def __init__(self) -> None:
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str) -> Task:
        cleaned = title.strip()
        if not cleaned:
            raise TodoError("Task title cannot be empty.")
        task = Task(task_id=self._next_id, title=cleaned, completed=False)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def list_tasks(self) -> list[Task]:
        return list(self._tasks)

    def complete_task(self, task_id: int) -> Task:
        task = self._find_task(task_id)
        task.completed = True
        return task

    def delete_task(self, task_id: int) -> Task:
        task = self._find_task(task_id)
        self._tasks.remove(task)
        return task

    def _find_task(self, task_id: int) -> Task:
        for task in self._tasks:
            if task.task_id == task_id:
                return task
        raise TodoError(f"Task #{task_id} not found.")


def parse_task_id(text: str) -> int:
    """Parse a positive integer task ID from user text."""
    try:
        value = int(text.strip())
    except (ValueError, AttributeError):
        raise TodoError(f"'{text}' is not a valid task number.") from None
    if value <= 0:
        raise TodoError("Task number must be a positive whole number.")
    return value


def format_task(task: Task) -> str:
    status = "x" if task.completed else " "
    return f"[{status}] #{task.task_id}: {task.title}"


def run_cli() -> None:
    """Run an interactive to-do loop in the terminal/output window."""
    todo = TodoList()
    print("To-Do List CLI")
    print("Commands: add | list | done | delete | quit")

    while True:
        command = input("\nCommand: ").strip().lower()
        if command in ("quit", "q"):
            print("Goodbye!")
            break

        try:
            if command == "add":
                title = input("Task title: ")
                task = todo.add_task(title)
                print(f"Added: {format_task(task)}")

            elif command == "list":
                tasks = todo.list_tasks()
                if not tasks:
                    print("No tasks yet.")
                else:
                    for task in tasks:
                        print(format_task(task))

            elif command in ("done", "complete"):
                task_id = parse_task_id(input("Task ID to mark done: "))
                task = todo.complete_task(task_id)
                print(f"Completed: {format_task(task)}")

            elif command in ("delete", "remove", "del"):
                task_id = parse_task_id(input("Task ID to delete: "))
                task = todo.delete_task(task_id)
                print(f"Deleted: {format_task(task)}")

            else:
                print("Unknown command. Try: add, list, done, delete, quit")

        except TodoError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    run_cli()
