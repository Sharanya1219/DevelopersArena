import json
import os
from datetime import datetime
from book import Book
from member import Member

BOOKS_FILE = "books.json"
MEMBERS_FILE = "members.json"
FINE_PER_DAY = 5


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.load_data()

    # ---------- FILE HANDLING ----------
    def load_data(self):
        if os.path.exists(BOOKS_FILE):
            with open(BOOKS_FILE, "r") as file:
                data = json.load(file)
                self.books = {k: Book.from_dict(v) for k, v in data.items()}

        if os.path.exists(MEMBERS_FILE):
            with open(MEMBERS_FILE, "r") as file:
                data = json.load(file)
                self.members = {k: Member.from_dict(v) for k, v in data.items()}

    def save_data(self):
        with open(BOOKS_FILE, "w") as file:
            json.dump({k: v.to_dict() for k, v in self.books.items()}, file, indent=4)

        with open(MEMBERS_FILE, "w") as file:
            json.dump({k: v.to_dict() for k, v in self.members.items()}, file, indent=4)

    # ---------- BOOK MANAGEMENT ----------
    def add_book(self, book):
        self.books[book.isbn] = book
        self.save_data()

    def search_books(self, keyword):
        keyword = keyword.lower()
        results = []
        for book in self.books.values():
            if (keyword in book.title.lower() or
                keyword in book.author.lower() or
                keyword in book.isbn):
                results.append(book)
        return results

    # ---------- MEMBER MANAGEMENT ----------
    def register_member(self, member):
        self.members[member.member_id] = member
        self.save_data()

    # ---------- BORROW / RETURN ----------
    def borrow_book(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.books.get(isbn)

        if not member:
            return "❌ Member not found"
        if not book:
            return "❌ Book not found"
        if not book.available:
            return "❌ Book already borrowed"
        if not member.can_borrow():
            return "❌ Borrow limit reached"

        book.check_out()
        member.borrow_book(isbn)
        self.save_data()
        return "✅ Book borrowed successfully"

    def return_book(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.books.get(isbn)

        if not member or isbn not in member.borrowed_books:
            return "❌ Invalid return operation"

        due_date = datetime.strptime(member.borrowed_books[isbn], "%Y-%m-%d")
        today = datetime.now()
        fine = 0

        if today > due_date:
            overdue_days = (today - due_date).days
            fine = overdue_days * FINE_PER_DAY

        member.return_book(isbn)
        book.return_book()
        self.save_data()

        return f"✅ Book returned successfully | Fine: ₹{fine}"
