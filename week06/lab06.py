"""Book classes for printed and electronic books."""

from datetime import date


class Book:
    """A printed book with publication details."""

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"{self.title} by {self.author} ({self.year})"

    def get_age(self):
        """Return the years since publication."""
        return date.today().year - self.year


class EBook(Book):
    """A book stored as a digital file."""

    def __init__(self, title, author, year, file_size):
        super().__init__(title, author, year)
        self.file_size = file_size

    def __str__(self):
        return f"{super().__str__()}, {self.file_size} MB"
