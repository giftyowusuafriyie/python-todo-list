import unittest

from todo import TodoError, TodoList, format_task, parse_task_id


class TestParseTaskId(unittest.TestCase):
    def test_valid_id_with_spaces(self):
        self.assertEqual(parse_task_id("  3 "), 3)

    def test_invalid_ids_rejected(self):
        for bad in ("", "abc", "0", "-2", "1.5"):
            with self.subTest(raw=bad):
                with self.assertRaises(TodoError):
                    parse_task_id(bad)


class TestTodoList(unittest.TestCase):
    def test_add_and_list_tasks(self):
        todo = TodoList()
        t1 = todo.add_task("  Buy groceries  ")
        t2 = todo.add_task("Review notes")

        self.assertEqual(t1.task_id, 1)
        self.assertEqual(t1.title, "Buy groceries")
        self.assertFalse(t1.completed)

        tasks = todo.list_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[1].task_id, 2)

    def test_empty_title_rejected(self):
        todo = TodoList()
        with self.assertRaises(TodoError):
            todo.add_task("   ")

    def test_complete_task(self):
        todo = TodoList()
        task = todo.add_task("Submit assignment")
        todo.complete_task(task.task_id)
        self.assertTrue(todo.list_tasks()[0].completed)
        self.assertEqual(format_task(todo.list_tasks()[0]), "[x] #1: Submit assignment")

    def test_delete_task(self):
        todo = TodoList()
        t1 = todo.add_task("First")
        t2 = todo.add_task("Second")
        todo.delete_task(t1.task_id)

        remaining = todo.list_tasks()
        self.assertEqual(len(remaining), 1)
        self.assertEqual(remaining[0].task_id, t2.task_id)

    def test_missing_task_id_raises_error(self):
        todo = TodoList()
        with self.assertRaises(TodoError):
            todo.complete_task(99)
        with self.assertRaises(TodoError):
            todo.delete_task(99)


if __name__ == "__main__":
    unittest.main()
