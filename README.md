# Todo CLI App

A simple command-line Todo application built with Python.

This project helps beginners learn:
- Python fundamentals
- File handling / DB handling
- JSON storage
- CRUD operations
- CLI development with argparse

---

# Features

- Add tasks
- List tasks
- Mark tasks as completed
- Delete tasks
- Filter pending/completed tasks
- Store tasks in JSON format

---

# Project Structure

```bash
todo_cli/
│
├── todo.py
├── tasks.json (now used -> sqlite)
└── README.md
```

---

# Requirements

- Python 3.8+

Check version:

```bash
python --version
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/at9596/todo_cli
```

Move into the project directory:

```bash
cd todo_cli
```

---

# Usage

## Add Task

```bash
python todo.py add "Learn Django"
```

---

## List All Tasks

```bash
python todo.py list
```

---

## List Pending Tasks

```bash
python todo.py list --filter pending
```

---

## List Completed Tasks

```bash
python todo.py list --filter completed
```

---

## Mark Task as Completed

```bash
python todo.py done 1
```

---

## Delete Task

```bash
python todo.py delete 1
```

---

# Example Output

```bash
1. [✗] Learn Django
2. [✓] Build API
```

---

# Example tasks.json later change to sqlite

```json
[
    {
        "id": 1,
        "title": "Learn Django",
        "completed": false
    }
]
```

---

# Concepts Learned

This project covers:

- argparse
- JSON handling
- File I/O
- CRUD logic
- Functions
- Loops
- Conditionals
- Python project structure

---

# Future Improvements

Possible enhancements:

- SQLite database support(Implemented)
- Due dates
- Task priorities
- Search functionality
- Colored terminal output
- Docker support
- Unit testing
- Typer-based CLI
- User authentication

---

# Tech Stack

- Python
- argparse
- JSON
- sqlite

---


# requirements.txt

```txt
# No external dependencies required
# Uses only Python standard library

```

# Author

Abhishek Tanwar
