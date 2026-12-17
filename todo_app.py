"""A small command-line to-do list that saves tasks in a JSON file."""

# Standard-library modules provide timestamps and JSON file storage.
from datetime import datetime
import json


class TodoList:
    """Store, display, update, and persist the user's tasks."""

    def __init__(self):
        # Each task is stored as a dictionary inside this list.
        self.tasks = []
        # The JSON file is created in the directory where the app is run.
        self.filename = "tasks.json"
        # Keep IDs unique as tasks are added, including after the app restarts.
        self.id_counter = 1
        self.load_tasks()

    def add_task(self, description):
        """Create a task, add it to the list, and save the updated data."""
        task = {
            'id': self.id_counter,
            'description': description,
            'completed': False,
            'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        # Add the task before moving the counter on to the next available ID.
        self.tasks.append(task)
        self.id_counter += 1
        self.save_task()
        print(f"Task '{description}' added successfully!")

    def view_tasks(self):
        """Print each task and show whether it is complete."""
        if not self.tasks:
            print("\nNo tasks found!")
            return

        print("\nYour To-Do List: ")
        print("-" * 50)

        # A check mark represents a completed task; a blank means it is pending.
        for task in self.tasks:
            status = "✓" if task['completed'] else " "
            print(f"{task['id']}. [{status}] {task['description']}")
        print("-" * 50)

    def complete_task(self, task_id):
        """Find a task by ID, mark it complete, and save the change."""
        for task in self.tasks:
            if task['id'] == task_id:
                task['completed'] = True
                self.save_task()
                print(f"Task {task_id} marked as completed!")
                return
        print(f"Task with ID {task_id} not found!")

    def delete_task(self, task_id):
        """Find a task by ID, remove it from the list, and save the change."""
        for task in self.tasks:
            if task['id'] == task_id:
                self.tasks.remove(task)
                self.save_task()
                print(f"Task {task_id} deleted!")
                return
        print(f"Task with ID {task_id} not found!")

    def save_task(self):
        """Write the task list and next ID to the JSON data file."""
        data = {
            'tasks': self.tasks,
            'id_counter': self.id_counter
        }
        # The context manager closes the file automatically when writing ends.
        with open(self.filename, 'w') as file:
            json.dump(data, file, indent=2)

    def load_tasks(self):
        """Restore saved tasks, or start with an empty list on first run."""
        try:
            with open(self.filename, 'r') as file:
                data = json.load(file)
                self.tasks = data.get('tasks', [])
                # The default also supports files saved before IDs were persisted.
                self.id_counter = data.get('id_counter', 1)
        except FileNotFoundError:
            # No data file is expected the first time the app is launched.
            self.tasks = []
            self.id_counter = 1


def main():
    """Run the interactive menu until the user chooses to exit."""
    # One TodoList object holds the current state for this run of the app.
    todo = TodoList()

    while True:
        print("\n=== To-Do List Application ===")
        print("1. Add task")
        print("2. View task")
        print("3. Complete task")
        print("4. Delete task")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        # Route each menu choice to the matching TodoList operation.
        if choice == '1':
            description = input("Enter task description: ")
            todo.add_task(description=description)
        elif choice == '2':
            todo.view_tasks()
        elif choice == '3':
            todo.view_tasks()
            try:
                task_id = int(input("Enter task ID to mark as completed: "))
                todo.complete_task(task_id=task_id)
            except ValueError:
                print("Please enter a valid task ID!")
        elif choice == '4':
            todo.view_tasks()
            try:
                task_id = int(input("Enter task ID to delete: "))
                todo.delete_task(task_id=task_id)
            except ValueError:
                print("Please enter a valid task ID!")
        elif choice == '5':
            print("Thank you for using the To-Do List Application!")
            break
        else:
            print("Invalid choice! Please try again.")


# Run the menu only when this file is executed directly, not when imported.
if __name__ == "__main__":
    main()
