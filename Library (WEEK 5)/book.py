class Book:
    def __init__(self, title, author, isbn, year, available=True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.year = year
        self.available = available

    def check_out(self):
        if self.available:
            self.available = False
            return True
        return False

    def return_book(self):
        self.available = True

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"{self.title} | {self.author} | ISBN: {self.isbn} | {status}"

    def to_dict(self):
        return self.__dict__

    @staticmethod
    def from_dict(data):
        return Book(**data)
