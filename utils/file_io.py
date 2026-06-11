import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "../data/db.json")


def load_data():
    """Load all data from the JSON file. Returns a clean default if missing."""
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"users": [], "projects": [], "tasks": []}
    except json.JSONDecodeError:
        print("Warning: data file is corrupted. Starting fresh.")
        return {"users": [], "projects": [], "tasks": []}


def save_data(users, projects, tasks):
    """Persist all objects to the JSON file."""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    data = {
        "users": [u.to_dict() for u in users],
        "projects": [p.to_dict() for p in projects],
        "tasks": [t.to_dict() for t in tasks],
    }
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def seed_data():
    """Load saved data back into model class registries."""
    from models.user import User
    from models.project import Project
    from models.task import Task

    User.reset()
    Project.reset()
    Task.reset()

    data = load_data()
    for u in data.get("users", []):
        User.from_dict(u)
    for p in data.get("projects", []):
        Project.from_dict(p)
    for t in data.get("tasks", []):
        Task.from_dict(t)
