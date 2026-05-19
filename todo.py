import argparse
import json
import os
import sqlite3
import pdb

CON = sqlite3.connect("tutorial.db")
CUR = CON.cursor()

TASKS_FILE = "tasks.json"

# ------------------
# Helpful functions
# -------------------


def load_tasks():
    res = CUR.execute("SELECT * FROM task")

    rows = res.fetchall()

    tasks = []
    
    for row in rows:
        tasks.append({"id": row[0], "title": row[1], "completed": bool(row[2])})

    return tasks


def save_tasks(task):
    CUR.execute(
        "INSERT INTO task(title, completed) VALUES (?, ?)",
        (task["title"], task["completed"]),
    )
    CON.commit()
    res = CUR.execute("SELECT * FROM task")
    print(res.fetchall())
    print(task)


def init_db():
    CUR.execute("""
    CREATE TABLE IF NOT EXISTS task (
        id INTEGER PRIMARY KEY,
        title TEXT,
        completed BOOLEAN
    )
    """)

    CON.commit()
    print("DB created successfully")


def add_task(title):
    task = {"title": title, "completed": False}

    save_tasks(task)
    print(f"Task added: {title}")


def list_tasks(filter_type=None):
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:

        if filter_type == "completed" and not task["completed"]:
            continue

        if filter_type == "pending" and task["completed"]:
            continue

        status = "✓" if task["completed"] else "✗"

        print(f'{task["id"]}. [{status}] {task["title"]}')


def complete_task(task_id):

    CUR.execute(
        "UPDATE task SET completed = ? WHERE id = ?",
        (True, task_id)
    )

    CON.commit()

    print(f"Task {task_id} marked as completed")

def delete_task(task_id):

    CUR.execute(
        "DELETE FROM task WHERE id = ?",
        (task_id,)
    )

    CON.commit()

    print(f"Task deleted: {task_id}")

# intialize database
init_db()
# CLI setup

parser = argparse.ArgumentParser(description="Todo CLI App")

subparsers = parser.add_subparsers(dest="command")


# Add Command
add_parser = subparsers.add_parser("add")
add_parser.add_argument("title")


# List Command
list_parser = subparsers.add_parser("list")
list_parser.add_argument("--filter", choices=["completed", "pending"], required=False)


# Complete Command
done_parser = subparsers.add_parser("done")
done_parser.add_argument("id", type=int)


# Delete Command
delete_parser = subparsers.add_parser("delete")
delete_parser.add_argument("id", type=int)


args = parser.parse_args()


# ---------------------------
# Command Execution
# ---------------------------

if args.command == "add":
    add_task(args.title)

elif args.command == "list":
    list_tasks(args.filter)

elif args.command == "done":
    complete_task(args.id)

elif args.command == "delete":
    delete_task(args.id)

else:
    parser.print_help()
