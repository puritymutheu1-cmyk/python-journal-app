from rich.console import Console
from rich.table import Table
from rich import box

console = Console()


def print_success(message):
    console.print(f"[bold green]✔ {message}[/bold green]")


def print_error(message):
    console.print(f"[bold red]✘ {message}[/bold red]")


def print_info(message):
    console.print(f"[bold cyan]ℹ {message}[/bold cyan]")


def display_users(users):
    if not users:
        print_info("No users found.")
        return
    table = Table(title="Users", box=box.ROUNDED)
    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Name", style="white")
    table.add_column("Email", style="magenta")
    for u in users:
        table.add_row(str(u.id), u.name, u.email)
    console.print(table)


def display_projects(projects):
    if not projects:
        print_info("No projects found.")
        return
    table = Table(title="Projects", box=box.ROUNDED)
    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Title", style="white")
    table.add_column("Description", style="yellow")
    table.add_column("Due Date", style="green")
    table.add_column("User ID", style="magenta", justify="center")
    for p in projects:
        table.add_row(str(p.id), p.title, p.description, p.due_date, str(p.user_id))
    console.print(table)


def display_tasks(tasks):
    if not tasks:
        print_info("No tasks found.")
        return
    table = Table(title="Tasks", box=box.ROUNDED)
    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Title", style="white")
    table.add_column("Status", style="yellow")
    table.add_column("Assigned To", style="green")
    table.add_column("Project ID", style="magenta", justify="center")
    for t in tasks:
        status_color = "green" if t.status == "complete" else "yellow" if t.status == "in_progress" else "red"
        table.add_row(str(t.id), t.title, f"[{status_color}]{t.status}[/{status_color}]", t.assigned_to, str(t.project_id))
    console.print(table)
