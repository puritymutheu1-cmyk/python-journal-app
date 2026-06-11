import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from models.user import User
from models.project import Project
from models.task import Task


@pytest.fixture(autouse=True)
def reset_all():
    """Reset all class registries before each test."""
    User.reset()
    Project.reset()
    Task.reset()


# ── User tests ────────────────────────────────────────────────────────────────

class TestUser:
    def test_creates_user(self):
        u = User("Alice", "alice@example.com")
        assert u.name == "Alice"
        assert u.email == "alice@example.com"

    def test_user_id_increments(self):
        u1 = User("Alice", "alice@example.com")
        u2 = User("Bob", "bob@example.com")
        assert u2.id == u1.id + 1

    def test_user_added_to_all(self):
        u = User("Alice", "alice@example.com")
        assert u in User.all()

    def test_find_by_id(self):
        u = User("Alice", "alice@example.com")
        assert User.find_by_id(u.id) == u

    def test_find_by_email(self):
        u = User("Alice", "alice@example.com")
        assert User.find_by_email("alice@example.com") == u

    def test_invalid_name_raises(self):
        with pytest.raises(ValueError):
            User("", "alice@example.com")

    def test_invalid_email_raises(self):
        with pytest.raises(ValueError):
            User("Alice", "notanemail")

    def test_user_str(self):
        u = User("Alice", "alice@example.com")
        assert "Alice" in str(u)

    def test_user_projects(self):
        u = User("Alice", "alice@example.com")
        p = Project("Journal", "desc", "2025-12-31", u.id)
        assert p in u.projects()

    def test_to_dict(self):
        u = User("Alice", "alice@example.com")
        d = u.to_dict()
        assert d["name"] == "Alice"
        assert d["email"] == "alice@example.com"


# ── Project tests ─────────────────────────────────────────────────────────────

class TestProject:
    def test_creates_project(self):
        u = User("Alice", "alice@example.com")
        p = Project("My Journal", "A journal", "2025-12-31", u.id)
        assert p.title == "My Journal"
        assert p.user_id == u.id

    def test_project_added_to_all(self):
        u = User("Alice", "alice@example.com")
        p = Project("My Journal", "A journal", "2025-12-31", u.id)
        assert p in Project.all()

    def test_find_by_id(self):
        u = User("Alice", "alice@example.com")
        p = Project("My Journal", "A journal", "2025-12-31", u.id)
        assert Project.find_by_id(p.id) == p

    def test_invalid_title_raises(self):
        with pytest.raises(ValueError):
            Project("", "desc", "2025-12-31", 1)

    def test_project_tasks(self):
        u = User("Alice", "alice@example.com")
        p = Project("My Journal", "A journal", "2025-12-31", u.id)
        t = Task("Write entry", "pending", "Alice", p.id)
        assert t in p.tasks()

    def test_to_dict(self):
        u = User("Alice", "alice@example.com")
        p = Project("My Journal", "A journal", "2025-12-31", u.id)
        d = p.to_dict()
        assert d["title"] == "My Journal"


# ── Task tests ────────────────────────────────────────────────────────────────

class TestTask:
    def test_creates_task(self):
        u = User("Alice", "alice@example.com")
        p = Project("Journal", "desc", "2025-12-31", u.id)
        t = Task("Write entry", "pending", "Alice", p.id)
        assert t.title == "Write entry"
        assert t.status == "pending"

    def test_task_added_to_all(self):
        u = User("Alice", "alice@example.com")
        p = Project("Journal", "desc", "2025-12-31", u.id)
        t = Task("Write entry", "pending", "Alice", p.id)
        assert t in Task.all()

    def test_complete_method(self):
        u = User("Alice", "alice@example.com")
        p = Project("Journal", "desc", "2025-12-31", u.id)
        t = Task("Write entry", "pending", "Alice", p.id)
        msg = t.complete()
        assert t.status == "complete"
        assert "complete" in msg

    def test_invalid_status_raises(self):
        with pytest.raises(ValueError):
            Task("Write entry", "done", "Alice", 1)

    def test_invalid_title_raises(self):
        with pytest.raises(ValueError):
            Task("", "pending", "Alice", 1)

    def test_find_by_id(self):
        u = User("Alice", "alice@example.com")
        p = Project("Journal", "desc", "2025-12-31", u.id)
        t = Task("Write entry", "pending", "Alice", p.id)
        assert Task.find_by_id(t.id) == t

    def test_to_dict(self):
        u = User("Alice", "alice@example.com")
        p = Project("Journal", "desc", "2025-12-31", u.id)
        t = Task("Write entry", "pending", "Alice", p.id)
        d = t.to_dict()
        assert d["title"] == "Write entry"
        assert d["status"] == "pending"
