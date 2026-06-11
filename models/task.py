VALID_STATUSES = ("pending", "in_progress", "complete")


class Task:
    """Represents a task within a Project."""

    _all = []
    _id_counter = 1

    def __init__(self, title, status, assigned_to, project_id):
        self.title = title
        self.status = status
        self.assigned_to = assigned_to
        self.project_id = project_id
        self.id = Task._id_counter
        Task._id_counter += 1
        Task._all.append(self)

    # ── properties ────────────────────────────────────────────────────────────

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Task title must be a non-empty string.")
        self._title = value.strip()

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in VALID_STATUSES:
            raise ValueError(f"Status must be one of {VALID_STATUSES}.")
        self._status = value

    @property
    def assigned_to(self):
        return self._assigned_to

    @assigned_to.setter
    def assigned_to(self, value):
        self._assigned_to = value.strip() if isinstance(value, str) else ""

    # ── class methods ─────────────────────────────────────────────────────────

    @classmethod
    def all(cls):
        return cls._all

    @classmethod
    def find_by_id(cls, task_id):
        return next((t for t in cls._all if t.id == task_id), None)

    @classmethod
    def reset(cls):
        cls._all = []
        cls._id_counter = 1

    # ── instance methods ──────────────────────────────────────────────────────

    def complete(self):
        self.status = "complete"
        return f"Task '{self.title}' marked as complete."

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to,
            "project_id": self.project_id,
        }

    @classmethod
    def from_dict(cls, data):
        task = cls.__new__(cls)
        task._title = data["title"]
        task._status = data["status"]
        task._assigned_to = data.get("assigned_to", "")
        task.project_id = data["project_id"]
        task.id = data["id"]
        if task.id >= cls._id_counter:
            cls._id_counter = task.id + 1
        cls._all.append(task)
        return task

    def __repr__(self):
        return f"<Task id={self.id} title={self.title} status={self.status}>"

    def __str__(self):
        return f"[{self.id}] {self.title} | Status: {self.status} | Assigned: {self.assigned_to}"
