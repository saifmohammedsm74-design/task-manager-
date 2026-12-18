"""Simple colourful Task Manager (command line).

Features: add, show, complete, edit, delete tasks.
Tasks are saved in a file called tasks.json, so they stay after you close the program.
"""

import json
import os

# ---------- 1. Colours (ANSI codes) ----------
os.system("")  # makes colours work in the Windows terminal too


class C:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    GRAY = "\033[90m"


FILE_NAME = "tasks.json"


# ---------- 2. Saving and loading ----------
def load_tasks():
    """Read tasks from the file. If the file does not exist, return an empty list."""
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_tasks(tasks):
    """Write the list of tasks to the file."""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


# ---------- 3. Main features ----------
def add_task(tasks, title):
    title = title.strip()
    if not title:
        return None
    # new id = biggest id + 1 (so ids never repeat, even after deleting)
    new_id = max((t["id"] for t in tasks), default=0) + 1
    task = {"id": new_id, "title": title, "done": False}
    tasks.append(task)
    save_tasks(tasks)
    return task


def find_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def complete_task(tasks, task_id):
    task = find_task(tasks, task_id)
    if task is None:
        return False
    task["done"] = True
    save_tasks(tasks)
    return True


def edit_task(tasks, task_id, new_title):
    task = find_task(tasks, task_id)
    new_title = new_title.strip()
    if task is None or not new_title:
        return False
    task["title"] = new_title
    save_tasks(tasks)
    return True


def delete_task(tasks, task_id):
    task = find_task(tasks, task_id)
    if task is None:
        return False
    tasks.remove(task)
    save_tasks(tasks)
    return True


# ---------- 4. Showing things on the screen ----------
def show_tasks(tasks):
    print(f"\n{C.BOLD}{C.CYAN}=== Your Tasks ==={C.RESET}")
    if not tasks:
        print(f"{C.GRAY}No tasks yet. Add your first one!{C.RESET}")
        return
    for t in tasks:
        if t["done"]:
            print(f"{C.GREEN}[{t['id']}] [x] {t['title']}{C.RESET}")
        else:
            print(f"{C.YELLOW}[{t['id']}] [ ] {t['title']}{C.RESET}")
    done = sum(1 for t in tasks if t["done"])
    print(f"{C.GRAY}Done: {done}/{len(tasks)}{C.RESET}")


def show_menu():
    print(f"\n{C.BOLD}{C.BLUE}===== TASK MANAGER ====={C.RESET}")
    print(f"{C.CYAN}1.{C.RESET} Add task")
    print(f"{C.CYAN}2.{C.RESET} Show all tasks")
    print(f"{C.CYAN}3.{C.RESET} Mark task as completed")
    print(f"{C.CYAN}4.{C.RESET} Edit task")
    print(f"{C.CYAN}5.{C.RESET} Delete task")
    print(f"{C.CYAN}6.{C.RESET} Exit")


def ask_id(message):
    """Ask the user for a task number. Return None if it is not a number."""
    try:
        return int(input(message))
    except ValueError:
        print(f"{C.RED}Please enter a number.{C.RESET}")
        return None


def ok(text):
    print(f"{C.GREEN}{text}{C.RESET}")


def error(text):
    print(f"{C.RED}{text}{C.RESET}")


# ---------- 5. The main loop ----------
def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input(f"{C.BOLD}Choose (1-6): {C.RESET}").strip()

        if choice == "1":
            title = input("Task title: ")
            if add_task(tasks, title):
                ok("Task added!")
            else:
                error("The title cannot be empty.")

        elif choice == "2":
            show_tasks(tasks)

        elif choice == "3":
            show_tasks(tasks)
            task_id = ask_id("Task number to complete: ")
            if task_id is not None:
                ok("Task completed!") if complete_task(tasks, task_id) else error("Task not found.")

        elif choice == "4":
            show_tasks(tasks)
            task_id = ask_id("Task number to edit: ")
            if task_id is not None:
                new_title = input("New title: ")
                ok("Task updated!") if edit_task(tasks, task_id, new_title) else error("Task not found or title is empty.")

        elif choice == "5":
            show_tasks(tasks)
            task_id = ask_id("Task number to delete: ")
            if task_id is not None:
                ok("Task deleted!") if delete_task(tasks, task_id) else error("Task not found.")

        elif choice == "6":
            print(f"{C.CYAN}Bye!{C.RESET}")
            break

        else:
            error("Invalid choice, try 1-6.")


# This line runs main() only when you run this file directly
if __name__ == "__main__":
    main()
