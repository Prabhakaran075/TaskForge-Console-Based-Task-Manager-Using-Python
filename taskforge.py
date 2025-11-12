import json
import os
from datetime import datetime, timedelta


class Task:
    """Represents a single task with details."""
    def __init__(self, id, title, priority, due_date, status="Pending"):
        self.id = id
        self.title = title
        self.priority = priority
        self.due_date = due_date
        self.status = status

    def to_dict(self):
        """Convert task object to dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "priority": self.priority,
            "due_date": self.due_date,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        """Recreate a Task object from dictionary."""
        return cls(
            id=data["id"],
            title=data["title"],
            priority=data["priority"],
            due_date=data["due_date"],
            status=data["status"]
        )


class TaskManager:
    """Manages all tasks using OOP structure."""
    def __init__(self):
        self.task_list = []
        self.load_from_file()

    def generate_id(self):
        return len(self.task_list) + 1

    def add_task(self):
        print("\n🟢 Add New Task")
        title = input("Enter task title: ").strip()
        priority = input("Priority (Low/Medium/High): ").capitalize()
        due_date = input("Due date (YYYY-MM-DD): ")

        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("❌ Invalid date format. Try again.")
            return

        task = Task(self.generate_id(), title, priority, due_date)
        self.task_list.append(task)
        print("✅ Task added successfully!")
        self.save_to_file()

    def view_tasks(self, filtered=None):
        print("\n📋 Task List")
        if not self.task_list:
            print("No tasks available.")
            return

        tasks_to_show = self.filter_tasks(filtered) if filtered else self.task_list
        print(f"{'ID':<5} {'Title':<25} {'Priority':<10} {'Due Date':<12} {'Status':<10}")
        print("-" * 70)
        for task in tasks_to_show:
            print(f"{task.id:<5} {task.title:<25} {task.priority:<10} {task.due_date:<12} {task.status:<10}")

    def update_task(self):
        try:
            task_id = int(input("Enter Task ID to update: "))
        except ValueError:
            print("❌ Invalid ID.")
            return

        task = next((t for t in self.task_list if t.id == task_id), None)
        if not task:
            print("❌ Task not found.")
            return

        print(f"Editing Task: {task.title}")
        task.title = input(f"New Title ({task.title}): ") or task.title
        task.priority = input(f"New Priority ({task.priority}): ") or task.priority
        task.due_date = input(f"New Due Date ({task.due_date}): ") or task.due_date
        print("✅ Task updated successfully!")
        self.save_to_file()

    def mark_complete(self):
        try:
            task_id = int(input("Enter Task ID to mark complete: "))
        except ValueError:
            print("❌ Invalid ID.")
            return

        for task in self.task_list:
            if task.id == task_id:
                task.status = "Completed"
                print("✅ Task marked as completed!")
                self.save_to_file()
                return
        print("❌ Task not found.")

    def delete_task(self):
        try:
            task_id = int(input("Enter Task ID to delete: "))
        except ValueError:
            print("❌ Invalid ID.")
            return

        self.task_list = [t for t in self.task_list if t.id != task_id]
        print("🗑️ Task deleted successfully!")
        self.save_to_file()

    def filter_tasks(self, by):
        if by == "status":
            status = input("Enter status (Pending/Completed): ").capitalize()
            return [t for t in self.task_list if t.status == status]

        elif by == "due_date":
            today = datetime.today().date()
            print("1. Today’s tasks\n2. This week’s tasks")
            choice = input("Choose option: ")

            if choice == "1":
                return [t for t in self.task_list if t.due_date == today.strftime("%Y-%m-%d")]
            elif choice == "2":
                week_later = today + timedelta(days=7)
                return [t for t in self.task_list if today.strftime("%Y-%m-%d") <= t.due_date <= week_later.strftime("%Y-%m-%d")]

        return self.task_list

    def save_to_file(self):
        with open("tasks.json", "w") as f:
            json.dump([t.to_dict() for t in self.task_list], f, indent=4)

    def load_from_file(self):
        if os.path.exists("tasks.json"):
            with open("tasks.json", "r") as f:
                data = json.load(f)
                self.task_list = [Task.from_dict(d) for d in data]


def main():
    manager = TaskManager()

    while True:
        print("\n🧭 TaskForge Menu")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. View by Status")
        print("4. View by Due Date")
        print("5. Update Task")
        print("6. Mark as Complete")
        print("7. Delete Task")
        print("8. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            manager.add_task()
        elif choice == "2":
            manager.view_tasks()
        elif choice == "3":
            manager.view_tasks(filtered="status")
        elif choice == "4":
            manager.view_tasks(filtered="due_date")
        elif choice == "5":
            manager.update_task()
        elif choice == "6":
            manager.mark_complete()
        elif choice == "7":
            manager.delete_task()
        elif choice == "8":
            print("👋 Exiting TaskForge. All changes saved.")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
