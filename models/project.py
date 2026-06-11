class Project:
    """Represents a journal project belonging to a User."""

    _all = []
    _id_counter = 1

    def __init__(self, title, description, due_date, user_id):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.user_id = user_id
        self.id = Project._id_counter
        Project._id_counter += 1
        Project._all.append(self)

    # ── properties ───────────────────────────────────────────────────────────

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Title must be a non-empty string.")
        self._title = value.strip()

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        self._description = value.strip() if isinstance(value, str) else ""

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        self._due_date = value.strip() if isinstance(value, str) else ""

    # ── class methods ─────────────────────────────────────────────────────────

    @classmethod
    def all(cls):
        return cls._all

    @classmethod
    def find_by_id(cls, project_id):
        return next((p for p in cls._all if p.id == project_id), None)

    @classmethod
    def reset(cls):
        cls._all = []
        cls._id_counter = 1

    # ── instance methods ──────────────────────────────────────────────────────

    def tasks(self):
        from models.task import Task
        return [t for t in Task.all() if t.project_id == self.id]

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "user_id": self.user_id,
        }

    @classmethod
    def from_dict(cls, data):
        project = cls.__new__(cls)
        project._title = data["title"]
        project._description = data.get("description", "")
        project._due_date = data.get("due_date", "")
        project.user_id = data["user_id"]
        project.id = data["id"]
        if project.id >= cls._id_counter:
            cls._id_counter = project.id + 1
        cls._all.append(project)
        return project

    def __repr__(self):
        return f"<Project id={self.id} title={self.title}>"

    def __str__(self):
        return f"[{self.id}] {self.title} | Due: {self.due_date} | {self.description}"
