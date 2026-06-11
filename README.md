# 📓 Journal App — CLI Task & Project Manager

A Python command-line application for managing users, journal projects, and tasks.
Built with OOP principles, `argparse` CLI, `rich` for beautiful terminal output, and JSON persistence.

---

## Features

- Manage **Users**, **Projects**, and **Tasks** from the terminal
- Full **CRUD** operations via CLI subcommands
- Data persisted to a local **JSON file**
- Beautiful table output powered by **rich**
- Fully tested with **pytest**

---

## Project Structure

```
journal-app/
├── main.py              # CLI entry point
├── models/
│   ├── person.py        # Base Person class
│   ├── user.py          # User class (inherits Person)
│   ├── project.py       # Project class
│   └── task.py          # Task class
├── utils/
│   ├── file_io.py       # JSON load/save/seed helpers
│   └── display.py       # Rich table display helpers
├── data/
│   └── db.json          # Persistent JSON data store
├── tests/
│   └── test_models.py   # Pytest unit tests
├── Pipfile
├── requirements.txt
└── README.md
```

---

## Setup Instructions