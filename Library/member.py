from datetime import datetime, timedelta

MAX_BORROW_LIMIT = 5

class Member:
    def __init__(self, name, member_id, borrowed_books=None):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = borrowed_books if borrowed_books else {}

    def can_borrow(self):
        return len(self.borrowed_books) < MAX_BORROW_LIMIT

    def borrow_book(self, isbn):
        due_date = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")
        self.borrowed_books[isbn] = due_date

    def return_book(self, isbn):
        return self.borrowed_books.pop(isbn, None)

    def to_dict(self):
        return self.__dict__

    @staticmethod
    def from_dict(data):
        return Member(**data)
