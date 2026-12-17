# Python To-Do List App

A beginner-friendly command-line to-do list written in Python. You can add,
view, complete, and delete tasks. Tasks are saved between runs in a JSON file.

## What you need

- Python 3 installed on your computer
- A terminal or command prompt
- No third-party Python packages; the app uses only Python's standard library

## Run the app

Open a terminal in the folder containing `todo_app.py`, then run:

```text
python todo_app.py
```

If your computer uses the `py` launcher instead, run:

```text
py todo_app.py
```

Follow the menu prompts to choose an action:

1. Add a task by entering its description.
2. View all tasks and their completion status.
3. Complete a task by entering its ID.
4. Delete a task by entering its ID.
5. Exit the application.

The app creates `tasks.json` in the current working directory when it saves
tasks. Keep this file if you want your tasks to be available the next time you
run the app.

## How the code is organized

- **Imports**: `datetime` creates a timestamp for new tasks, and `json` reads
  and writes the saved data.
- **`TodoList` class**: owns the task data and the operations that work on it.
- **`__init__`**: initializes an empty task list and loads saved data, if present.
- **`add_task`**: creates a task dictionary with an ID, description, completion
  status, and creation time; then saves it.
- **`view_tasks`**: loops through tasks and prints each task with a completion
  marker.
- **`complete_task` and `delete_task`**: find a task using its ID and update or
  remove it.
- **`save_task` and `load_tasks`**: store and restore the task list and next ID
  in JSON format.
- **`main`**: repeatedly displays the menu, reads the user's choice, and calls
  the appropriate operation. Invalid task IDs are handled with a message.
- **`if __name__ == "__main__"`**: starts the menu when you run this file
  directly, while allowing its class and functions to be imported elsewhere.

## Data format

Each task is represented as a dictionary similar to:

```json
{
  "id": 1,
  "description": "Read a Python tutorial",
  "completed": false,
  "created_at": "2026-12-17 19:19:22"
}
```

The JSON file also stores `id_counter`, so new tasks can continue with the
next ID after the app restarts.
