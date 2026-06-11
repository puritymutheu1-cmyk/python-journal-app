import argparse
import sys

from models.user import User
from models.project import Project
from models.task import Task
from utils.file_io import seed_data, save_data
from utils.display import (
    display_users, display_projects, display_tasks,
    print_success, print_error, print_info, console
)


# ── User handlers ─────────────────────────────────────────────────────────────

def handle_add_user(args):
    try:
        user = User(args.name, args.email)
        save_data(User.all(), Project.all(), Task.all())
        print_success(f"User '{user.name}' added with ID {user.id}.")
    except ValueError as e:
        print_error(str(e))


def handle_list_users(args):
    display_users(User.all())


def handle_delete_user(args):
    user = User.find_by_id(args.id)
    if not user:
        print_error(f"No user found with ID {args.id}.")
        return
    User._all.remove(user)
    save_data(User.all(), Project.all(), Task.all())
    print_success(f"User '{user.name}' deleted.")


# ── Project handlers ──────────────────────────────────────────────────────────

def handle_add_project(args):
    user = User.find_by_id(args.user_id)
    if not user:
        print_error(f"No user found with ID {args.user_id}.")
        return
    try:
        project = Project(args.title, args.description, args.due_date, args.user_id)
        save_data(User.all(), Project.all(), Task.all())
        print_success(f"Project '{project.title}' added with ID {project.id}.")
    except ValueError as e:
        print_error(str(e))


def handle_list_projects(args):
    if args.user_id:
        user = User.find_by_id(args.user_id)
        if not user:
            print_error(f"No user found with ID {args.user_id}.")
            return
        display_projects(user.projects())
    else:
        display_projects(Project.all())


def handle_delete_project(args):
    project = Project.find_by_id(args.id)
    if not project:
        print_error(f"No project found with ID {args.id}.")
        return
    Project._all.remove(project)
    save_data(User.all(), Project.all(), Task.all())
    print_success(f"Project '{project.title}' deleted.")


# ── Task handlers ─────────────────────────────────────────────────────────────

def handle_add_task(args):
    project = Project.find_by_id(args.project_id)
    if not project:
        print_error(f"No project found with ID {args.project_id}.")
        return
    try:
        task = Task(args.title, args.status, args.assigned_to, args.project_id)
        save_data(User.all(), Project.all(), Task.all())
        print_success(f"Task '{task.title}' added with ID {task.id}.")
    except ValueError as e:
        print_error(str(e))


def handle_list_tasks(args):
    if args.project_id:
        project = Project.find_by_id(args.project_id)
        if not project:
            print_error(f"No project found with ID {args.project_id}.")
            return
        display_tasks(project.tasks())
    else:
        display_tasks(Task.all())


def handle_complete_task(args):
    task = Task.find_by_id(args.id)
    if not task:
        print_error(f"No task found with ID {args.id}.")
        return
    msg = task.complete()
    save_data(User.all(), Project.all(), Task.all())
    print_success(msg)


def handle_delete_task(args):
    task = Task.find_by_id(args.id)
    if not task:
        print_error(f"No task found with ID {args.id}.")
        return
    Task._all.remove(task)
    save_data(User.all(), Project.all(), Task.all())
    print_success(f"Task '{task.title}' deleted.")


# ── CLI setup ─────────────────────────────────────────────────────────────────

def build_parser():
    parser = argparse.ArgumentParser(
        prog="journal",
        description="📓 Journal App — manage users, projects, and tasks from the CLI.",
        epilog="Run 'python main.py <command> --help' for details on any command.",
    )
    sub = parser.add_subparsers(dest="command", metavar="COMMAND")

    # ── add-user ──
    p_add_user = sub.add_parser("add-user", help="Add a new user")
    p_add_user.add_argument("--name", required=True, help="User's full name")
    p_add_user.add_argument("--email", required=True, help="User's email address")
    p_add_user.set_defaults(func=handle_add_user)

    # ── list-users ──
    p_list_users = sub.add_parser("list-users", help="List all users")
    p_list_users.set_defaults(func=handle_list_users)

    # ── delete-user ──
    p_del_user = sub.add_parser("delete-user", help="Delete a user by ID")
    p_del_user.add_argument("--id", required=True, type=int, help="User ID")
    p_del_user.set_defaults(func=handle_delete_user)

    # ── add-project ──
    p_add_proj = sub.add_parser("add-project", help="Add a new project")
    p_add_proj.add_argument("--title", required=True, help="Project title")
    p_add_proj.add_argument("--description", default="", help="Project description")
    p_add_proj.add_argument("--due-date", dest="due_date", default="", help="Due date (e.g. 2025-12-31)")
    p_add_proj.add_argument("--user-id", dest="user_id", required=True, type=int, help="Owner user ID")
    p_add_proj.set_defaults(func=handle_add_project)

    # ── list-projects ──
    p_list_proj = sub.add_parser("list-projects", help="List all projects")
    p_list_proj.add_argument("--user-id", dest="user_id", type=int, default=None, help="Filter by user ID")
    p_list_proj.set_defaults(func=handle_list_projects)

    # ── delete-project ──
    p_del_proj = sub.add_parser("delete-project", help="Delete a project by ID")
    p_del_proj.add_argument("--id", required=True, type=int, help="Project ID")
    p_del_proj.set_defaults(func=handle_delete_project)

    # ── add-task ──
    p_add_task = sub.add_parser("add-task", help="Add a task to a project")
    p_add_task.add_argument("--title", required=True, help="Task title")
    p_add_task.add_argument("--status", default="pending", choices=["pending", "in_progress", "complete"], help="Task status")
    p_add_task.add_argument("--assigned-to", dest="assigned_to", default="", help="Assignee name")
    p_add_task.add_argument("--project-id", dest="project_id", required=True, type=int, help="Parent project ID")
    p_add_task.set_defaults(func=handle_add_task)

    # ── list-tasks ──
    p_list_tasks = sub.add_parser("list-tasks", help="List all tasks")
    p_list_tasks.add_argument("--project-id", dest="project_id", type=int, default=None, help="Filter by project ID")
    p_list_tasks.set_defaults(func=handle_list_tasks)

    # ── complete-task ──
    p_complete = sub.add_parser("complete-task", help="Mark a task as complete")
    p_complete.add_argument("--id", required=True, type=int, help="Task ID")
    p_complete.set_defaults(func=handle_complete_task)

    # ── delete-task ──
    p_del_task = sub.add_parser("delete-task", help="Delete a task by ID")
    p_del_task.add_argument("--id", required=True, type=int, help="Task ID")
    p_del_task.set_defaults(func=handle_delete_task)

    return parser


if __name__ == "__main__":
    seed_data()
    parser = build_parser()

    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(0)

    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()
