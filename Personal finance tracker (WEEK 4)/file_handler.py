# file_handler.py
"""
Handles saving, loading, backing up, and importing/exporting expense data.
Supports JSON + CSV formats with error handling.
"""

import json
import csv
import os
from datetime import datetime
from typing import List
from expenses import Expense
from utils import ensure_data_dir, safe_write_file


DATA_DIR = ensure_data_dir("data")
DATA_FILE = os.path.join(DATA_DIR, "expenses.json")
BACKUP_DIR = ensure_data_dir("backup")


# ---------------------------
# JSON Save / Load
# ---------------------------

def save_expenses(expenses: List[Expense]) -> None:
    """Save all expenses to a JSON file with safe write."""
    data = [e.to_dict() for e in expenses]
    try:
        safe_write_file(DATA_FILE, json.dumps(data, indent=4))
    except PermissionError:
        print("❌ Permission denied while writing JSON file.")
    except Exception as e:
        print(f"❌ Error saving expenses: {e}")


def load_expenses() -> List[Expense]:
    """Load expenses from a JSON file, return empty list if missing or corrupt."""
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as f:
            raw = json.load(f)
            return [Expense.from_dict(item) for item in raw]
    except json.JSONDecodeError:
        print("⚠️ JSON file corrupted. Starting with empty data.")
        return []
    except Exception as e:
        print(f"❌ Error loading expenses: {e}")
        return []


# ---------------------------
# Backup System
# ---------------------------

def create_backup() -> str:
    """Create a timestamped backup of expenses.json."""
    if not os.path.exists(DATA_FILE):
        return "⚠️ No data to back up."

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = os.path.join(BACKUP_DIR, f"backup_{timestamp}.json")

    try:
        with open(DATA_FILE, "r") as src, open(backup_path, "w") as dst:
            dst.write(src.read())
        return f"✅ Backup created: {backup_path}"
    except Exception as e:
        return f"❌ Backup failed: {e}"


# ---------------------------
# CSV Import / Export
# ---------------------------

def export_csv(path: str) -> str:
    """Export expenses to a CSV file."""
    try:
        expenses = load_expenses()

        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["date", "amount", "category", "description"])
            for e in expenses:
                w.writerow([e.date.isoformat(), e.amount, e.category, e.description])

        return f"✅ Expenses exported to {path}"
    except Exception as e:
        return f"❌ CSV export failed: {e}"


def import_csv(path: str) -> str:
    """Import expenses from a CSV file and append to existing data."""
    if not os.path.exists(path):
        return "❌ CSV file not found."

    try:
        expenses = load_expenses()

        with open(path, "r") as f:
            r = csv.DictReader(f)
            for row in r:
                expenses.append(
                    Expense(
                        date=row["date"],
                        amount=row["amount"],
                        category=row["category"],
                        description=row["description"],
                    )
                )

        save_expenses(expenses)
        return "✅ CSV imported successfully."
    except Exception as e:
        return f"❌ CSV import failed: {e}"
