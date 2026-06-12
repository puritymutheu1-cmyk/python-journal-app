try:
    import click  # type: ignore
except ImportError:
    # Minimal fallback shim for environments without click installed.
    # Provides decorators and Choice used in this file so static analysis
    # and simple execution won't fail. This is not a full click replacement.
    class _ClickChoice:
        def __init__(self, choices):
            self.choices = choices

        def __repr__(self):
            return f"Choice({self.choices!r})"

    def _noop_decorator(*args, **kwargs):
        def _dec(f):
            return f
        return _dec

    class _ClickShim:
        Choice = _ClickChoice
        def group(self, *a, **k):
            return _noop_decorator()
        def command(self, *a, **k):
            return _noop_decorator()
        def option(self, *a, **k):
            return _noop_decorator()

    click = _ClickShim()

from models.user import User
from models.project import Project
from models.task import Task
from utils.file_io import seed_data, save_data
from utils.display import (
    display_users, display_projects, display_tasks,
    print_success, print_error, console
)


@click.group()
def cli():
    """📓 Journal App — manage users, projects, and tasks from the CLI."""
    seed_data()


# ── User commands ─────────────────────────────────────────────────────────────

@cli.group()
def user():
    """Manage users."""
    pass


@user.command("list")
def list_users():
    """List all users."""
    display_users(User.all())


@user.command("delete")
@click.option("--id", "user_id", required=True, type=int, help="User ID")
def delete_user(user_id):
    """Delete a user by ID."""
    user = User.find_by_id(user_id)
    if not user:
        print_error(f"No user found with ID {user_id}.")
        return
    User._all.remove(user)
    save_data(User.all(), Project.all(), Task.all())
    print_success(f"User '{user.name}' deleted.")


# ── Project commands ──────────────────────────────────────────────────────────

@cli.group()
def project():
    """Manage projects."""
    pass


@project.command("add")
@click.option("--title", required=True, help="Project title")
@click.option("--description", default="", help="Project description")
@click.option("--due-date", default="", help="Due date e.g. 2025-12-31")
@click.option("--user-id", required=True, type=int, help="Owner user ID")
def add_project(title, description, due_date, user_id):
    """Add a new project."""
    user = User.find_by_id(user_id)
    if not user:
        print_error(f"No user found with ID {user_id}.")
        return
    try:
        project = Project(title, description, due_date, user_id)
        save_data(User.all(), Project.all(), Task.all())
        print_success(f"Project '{project.title}' added with ID {project.id}.")
    except ValueError as e:
        print_error(str(e))


@project.command("list")
@click.option("--user-id", default=None, type=int, help="Filter by user ID")
def list_projects(user_id):
    """List all projects."""
    if user_id:
        user = User.find_by_id(user_id)
        if not user:
            print_error(f"No user found with ID {user_id}.")
            return
        display_projects(user.projects())
    else:
        display_projects(Project.all())


@project.command("delete")
@click.option("--id", "project_id", required=True, type=int, help="Project ID")
def delete_project(project_id):
    """Delete a project by ID."""
    project = Project.find_by_id(project_id)
    if not project:
        print_error(f"No project found with ID {project_id}.")
        return
    Project._all.remove(project)
    save_data(User.all(), Project.all(), Task.all())
    print_success(f"Project '{project.title}' deleted.")


# ── Task commands ─────────────────────────────────────────────────────────────

@cli.group()
def task():
    """Manage tasks."""
    pass


@task.command("add")
@click.option("--title", required=True, help="Task title")
@click.option("--status", default="pending", type=click.Choice(["pending", "in_progress", "complete"]), help="Task status")
@click.option("--assigned-to", default="", help="Assignee name")
@click.option("--project-id", required=True, type=int, help="Parent project ID")
def add_task(title, status, assigned_to, project_id):
    """Add a task to a project."""
    project = Project.find_by_id(project_id)
    if not project:
        print_error(f"No project found with ID {project_id}.")
        return
    try:
        task = Task(title, status, assigned_to, project_id)
        save_data(User.all(), Project.all(), Task.all())
        print_success(f"Task '{task.title}' added with ID {task.id}.")
    except ValueError as e:
        print_error(str(e))


@task.command("list")
@click.option("--project-id", default=None, type=int, help="Filter by project ID")
def list_tasks(project_id):
    """List all tasks."""
    if project_id:
        project = Project.find_by_id(project_id)
        if not project:
            print_error(f"No project found with ID {project_id}.")
            return
        display_tasks(project.tasks())
    else:
        display_tasks(Task.all())


@task.command("complete")
@click.option("--id", "task_id", required=True, type=int, help="Task ID")
def complete_task(task_id):
    """Mark a task as complete."""
    task = Task.find_by_id(task_id)
    if not task:
        print_error(f"No task found with ID {task_id}.")
        return
    msg = task.complete()
    save_data(User.all(), Project.all(), Task.all())
    print_success(msg)


@task.command("delete")
@click.option("--id", "task_id", required=True, type=int, help="Task ID")
def delete_task(task_id):
    """Delete a task by ID."""
    task = Task.find_by_id(task_id)
    if not task:
        print_error(f"No task found with ID {task_id}.")
        return
    Task._all.remove(task)
    save_data(User.all(), Project.all(), Task.all())
    print_success(f"Task '{task.title}' deleted.")


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    cli()