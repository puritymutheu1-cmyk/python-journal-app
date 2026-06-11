class Person:
    """Base class representing a person."""

    def __init__(self, name, email):
        self.name = name
        self.email = email

    def __repr__(self):
        return f"<Person name={self.name} email={self.email}>"

    def __str__(self):
        return f"{self.name} ({self.email})"
