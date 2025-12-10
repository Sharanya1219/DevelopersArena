# expenses.py
"""
Defines Expense and ExpenseManager classes with validation & search features.
"""

from datetime import date
from typing import List
from utils import parse_date, format_date


class Expense:
    """Represents a single expense entry."""

    def __init__(self, date, amount, category, description):
        # Allow date as string OR date object
        if isinstance(date, str):
            self.date = parse_date(date)
        else:
            self.date = date

        self.amount = float(amount)
        self.category = category.strip()
        self.description = description.strip()

    def to_dict(self):
        """Convert to JSON-serializable dictionary."""
        return {
            "date": format_date(self.date),
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
        }

    @staticmethod
    def from_dict(data):
        """Reconstruct Expense object from dictionary."""
        return Expense(
            date=data["date"],
            amount=data["amount"],
            category=data["category"],
            description=data["description"]
        )

    def __str__(self):
        return f"{self.date} | ₹{self.amount:.2f} | {self.category} | {self.description}"


class ExpenseManager:
    """Manages a list of expenses."""

    def __init__(self):
        self.expenses: List[Expense] = []

    # ---------------------------------------------------
    # Add Expense
    # ---------------------------------------------------
    def add_expense(self, expense: Expense):
        self.expenses.append(expense)

    def add_expense_from_user(self, date, amount, category, description):
        """Create an Expense object and add it."""
        e = Expense(date, amount, category, description)
        self.expenses.append(e)

    # ---------------------------------------------------
    # Remove Expense
    # ---------------------------------------------------
    def remove_expense(self, index: int):
        if 0 <= index < len(self.expenses):
            del self.expenses[index]
            return True
        return False

    # ---------------------------------------------------
    # Search
    # ---------------------------------------------------
    def search(self, keyword: str):
        """Search by amount, category, or description."""
        keyword = keyword.lower()
        results = []
        for e in self.expenses:
            if (keyword in str(e.amount).lower() or
                keyword in e.category.lower() or
                keyword in e.description.lower()):
                results.append(e)
        return results

    # ---------------------------------------------------
    # Get All
    # ---------------------------------------------------
    def get_all_expenses(self):
        return self.expenses
