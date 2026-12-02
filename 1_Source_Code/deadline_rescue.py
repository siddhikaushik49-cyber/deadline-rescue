"""Deadline Rescue - Rule-Based Academic Task Prioritizer (Milestone 2)

Course: Computational Thinking and Programming (2026CSAE100)

Priority rules (checked top to bottom, first match wins - same as flowchart):
    1. Completed task            -> Completed
    2. days left < 0             -> High   (overdue)
    3. days left <= 1            -> High   (due today or tomorrow)
    4. days left <= 3 and
       importance is 4 or 5      -> High   (important, due within 3 days)
    5. days left <= 7            -> Medium (due within 7 days)
    6. otherwise                 -> Low
"""

import csv
import os
from datetime import date, datetime

FILE_NAME = "tasks.csv"
FIELDS = ["name", "deadline", "importance", "completed"]
DATE_FORMAT = "%Y-%m-%d"
PRIORITY_ORDER = {"High": 0, "Medium": 1, "Low": 2}


# ---------------------------------------------------------------- storage
def load_tasks():
    """Read tasks from the CSV file. Returns a list of dictionaries."""
    tasks = []
    if not os.path.exists(FILE_NAME):
        return tasks
    try:
        with open(FILE_NAME, newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    tasks.append({
                        "name": row["name"],
                        "deadline": datetime.strptime(row["deadline"], DATE_FORMAT).date(),
                        "importance": int(row["importance"]),
                        "completed": row["completed"] == "True",
                    })
                except (KeyError, ValueError):
                    print("Skipped a damaged row in", FILE_NAME)
    except OSError:
        print("Could not read", FILE_NAME)
    return tasks


def save_tasks(tasks):
    """Write all tasks to the CSV file."""
    try:
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            for task in tasks:
          
                writer.writerow({
                    "name": task["name"],
                    "deadline": task["deadline"].strftime(DATE_FORMAT),
                    "importance": task["importance"],
                    "completed": task["completed"],
                })
    except OSError:
        print("Could not save tasks to", FILE_NAME)


# ------------------------------------------------------------ validation
def get_name():
    while True:
        name = input("Task name: ").strip()
        if name:
            return name
        print("Error: task name cannot be empty.")


def get_deadline():
    while True:
        text = input("Deadline (YYYY-MM-DD): ").strip()
        if not text:
            print("Error: deadline cannot be empty.")
            continue
        try:
            return datetime.strptime(text, DATE_FORMAT).date()
        except ValueError:
            print("Error: invalid date. Use YYYY-MM-DD, e.g. 2026-12-05.")


def get_importance():
    while True:
        text = input("Importance (1-5): ").strip()
        if text.isdigit() and 1 <= int(text) <= 5:
            return int(text)
        print("Error: enter a whole number from 1 to 5.")


def get_task_number(tasks):
    """Ask for a task number from the list; return its index or None."""
    if not tasks:
        print("No tasks yet.")
        return None
    show_tasks(tasks, numbered=True)
    text = input("Task number: ").strip()
    if text.isdigit() and 1 <= int(text) <= len(tasks):
        return int(text) - 1
    print("Error: no task with that number.")
    return None


# ------------------------------------------------------ computational core
def days_left(task, today=None):
    """Days from today until the deadline (negative if overdue)."""
    if today is None:
        today = date.today()
    return (task["deadline"] - today).days


def calculate_priority(task, today=None):
    """Return (priority, reason) using the flowchart rules."""
    if task["completed"]:
        return "Completed", "done"
    days = days_left(task, today)
    if days < 0:
        return "High", "overdue"
    elif days <= 1:
        return "High", "due today or tomorrow"
    elif days <= 3 and task["importance"] >= 4:
        return "High", "important, due within 3 days"
    elif days <= 7:
        return "Medium", "due within 7 days"
    else:
        return "Low", "more than 7 days away"


def sort_key(task):
    """High first, then Medium, then Low; fewer days left first."""
    priority, _ = calculate_priority(task)
    return (PRIORITY_ORDER[priority], days_left(task))


# ---------------------------------------------------------------- features
def add_task(tasks):
    task = {
        "name": get_name(),
        "deadline": get_deadline(),
        "importance": get_importance(),
        "completed": False,
    }
    tasks.append(task)
    save_tasks(tasks)
    priority, reason = calculate_priority(task)
    print(f"Added. Priority: {priority} ({reason}).")


def show_tasks(tasks, numbered=False):
    """Print pending tasks ranked by priority, then completed tasks."""
    pending = sorted([t for t in tasks if not t["completed"]], key=sort_key)
    done = [t for t in tasks if t["completed"]]
    if not tasks:
        print("No tasks yet.")
        return
    if numbered:
        # keep the numbering stable with the underlying list
        for number, task in enumerate(tasks, start=1):
            priority, reason = calculate_priority(task)
            print(f"{number}. {task['name']} | {task['deadline']} | "
                  f"importance {task['importance']} | {priority}")
        return
    print("\n--- PENDING (most urgent first) ---")
    if not pending:
        print("Nothing pending.")
    for task in pending:
        priority, reason = calculate_priority(task)
        days = days_left(task)
        print(f"[{priority:6}] {task['name']} | due {task['deadline']} "
              f"({days} days) | importance {task['importance']} | {reason}")
    print("\n--- COMPLETED ---")
    if not done:
        print("Nothing completed yet.")
    for task in done:
        print(f"[Done  ] {task['name']} | was due {task['deadline']}")


def update_task(tasks):
    index = get_task_number(tasks)
    if index is None:
        return
    task = tasks[index]
    print("Press Enter to keep the current value.")
    new_name = input(f"Name [{task['name']}]: ").strip()
    if new_name:
        task["name"] = new_name
    if input(f"Change deadline [{task['deadline']}]? (y/n): ").lower() == "y":
        task["deadline"] = get_deadline()
    if input(f"Change importance [{task['importance']}]? (y/n): ").lower() == "y":
        task["importance"] = get_importance()
    save_tasks(tasks)
    print("Task updated.")


def delete_task(tasks):
    index = get_task_number(tasks)
    if index is None:
        return
    removed = tasks.pop(index)
    save_tasks(tasks)
    print(f"Deleted '{removed['name']}'.")


def complete_task(tasks):
    index = get_task_number(tasks)
    if index is None:
        return
    tasks[index]["completed"] = True
    save_tasks(tasks)
    print(f"Marked '{tasks[index]['name']}' as completed.")


def show_summary(tasks):
    pending = [t for t in tasks if not t["completed"]]
    done = len(tasks) - len(pending)
    counts = {"High": 0, "Medium": 0, "Low": 0}
    overdue = 0
    for task in pending:
        counts[calculate_priority(task)[0]] += 1
        if days_left(task) < 0:
            overdue += 1
    print("\n=== WORKLOAD SUMMARY ===")
    print(f"Total tasks: {len(tasks)} | Pending: {len(pending)} | Completed: {done}")
    print(f"High: {counts['High']} | Medium: {counts['Medium']} | Low: {counts['Low']}")
    print(f"Overdue: {overdue}")
    upcoming = sorted([t for t in pending if 0 <= days_left(t) <= 7], key=days_left)
    print("Due in the next 7 days:")
    if not upcoming:
        print("  none")
    for task in upcoming:
        print(f"  {task['name']} - {task['deadline']} ({days_left(task)} days)")
    if len(tasks) > 0:
        print(f"Completion rate: {done / len(tasks) * 100:.0f}%")


# -------------------------------------------------------------------- menu
def menu():
    tasks = load_tasks()
    while True:
        print("\n===== DEADLINE RESCUE =====")
        print("1. Add task")
        print("2. View tasks (ranked)")
        print("3. Update task")
        print("4. Delete task")
        print("5. Mark task completed")
        print("6. Workload summary")
        print("7. Exit")
        choice = input("Choose an option (1-7): ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            complete_task(tasks)
        elif choice == "6":
            show_summary(tasks)
        elif choice == "7":
            print("Goodbye. Good luck with your deadlines!")
            break
        else:
            print("Invalid option. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    menu()
