from models.person import Person


class User(Person):
    """Represents a user who owns journal projects."""

    _all = []
    _id_counter = 1

    def __init__(self, name, email):
        super().__init__(name, email)
        self.id = User._id_counter
        User._id_counter += 1
        User._all.append(self)

    # ── properties ──────────────────────────────────────────────────────────

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name must be a non-empty string.")
        self._name = value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if not isinstance(value, str) or "@" not in value:
            raise ValueError("Email must contain '@'.")
        self._email = value.strip()

    # ── class methods ────────────────────────────────────────────────────────

    @classmethod
    def all(cls):
        return cls._all

    @classmethod
    def find_by_id(cls, user_id):
        return next((u for u in cls._all if u.id == user_id), None)

    @classmethod
    def find_by_email(cls, email):
        return next((u for u in cls._all if u.email == email), None)

    @classmethod
    def reset(cls):
        cls._all = []
        cls._id_counter = 1

    # ── instance methods ─────────────────────────────────────────────────────

    def projects(self):
        from models.project import Project
        return [p for p in Project.all() if p.user_id == self.id]

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email}

    @classmethod
    def from_dict(cls, data):
        user = cls.__new__(cls)
        user._name = data["name"]
        user._email = data["email"]
        user.id = data["id"]
        if user.id >= cls._id_counter:
            cls._id_counter = user.id + 1
        cls._all.append(user)
        return user

    def __repr__(self):
        return f"<User id={self.id} name={self.name}>"

    def __str__(self):
        return f"[{self.id}] {self.name} — {self.email}"
