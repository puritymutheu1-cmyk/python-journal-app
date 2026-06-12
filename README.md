# 📓 Journal App — CLI Task & Project Manager

A Python command-line application for managing users, journal projects, and tasks.

---

## What Is This App?

The Journal App is a program you run in the terminal. It lets you create users, organise work into projects, and break projects into tasks — all saved automatically so nothing is lost when you close the terminal.

---

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/your-username/python-journal-app.git
cd python-journal-app
```

**2. Install dependencies**

```bash
pipenv install
pipenv shell
```

**3. Run the app**

```bash
python main.py --help
```

---

## How It Works

All commands follow this pattern:

```bash
python main.py <command> <subcommand> [options]
```

### User Commands

| Command | What It Does | Example |
|---|---|---|
| `user list` | Show all users | `python main.py user list` |
| `user update` | Update a user's name | `python main.py user update --id 1 --name "Purity"` |
| `user delete` | Delete a user | `python main.py user delete --id 1` |

### Project Commands

| Command | What It Does | Example |
|---|---|---|
| `project add` | Create a new project | `python main.py project add --name "My Diary" --user-id 1` |
| `project list` | Show all projects | `python main.py project list` |
| `project update` | Rename a project | `python main.py project update --id 1 --name "New Name"` |
| `project delete` | Delete a project | `python main.py project delete --id 1` |

### Task Commands

| Command | What It Does | Example |
|---|---|---|
| `task add` | Add a task to a project | `python main.py task add --title "Write intro" --project-id 1` |
| `task list` | Show all tasks | `python main.py task list` |
| `task done` | Mark a task as complete | `python main.py task done --id 1` |
| `task delete` | Delete a task | `python main.py task delete --id 1` |

---

## Built With

- **Python 3** — core language
- **Click** — handles terminal commands
- **rich** — colourful, formatted terminal output
- **JSON** — saves your data locally
- **pytest** — automated testing

---

## Usage

Once the app is running, all commands follow this pattern:

```bash
python main.py [group] [command] [options]
```

To see all available commands at any time:

```bash
python main.py --help
```

To see commands under a specific group:

```bash
python main.py user --help
python main.py project --help
python main.py task --help
```

Example workflow — creating a project and adding a task:

```bash
# List existing users
python main.py user list

# Add a project for user with ID 1
python main.py project add --title "My Diary" --user-id 1

# Add a task to project with ID 1
python main.py task add --title "Write first entry" --project-id 1

# Mark the task as complete
python main.py task complete --id 1


# List all tasks
python main.py task list
```


---

## Author

**Purity Mutheu**
GitHub: [@puritymutheucmyk-1](https://github.com/puritymutheucmyk-1)
Project repo: [python-journal-app](https://github.com/puritymutheucmyk-1/python-journal-app)




