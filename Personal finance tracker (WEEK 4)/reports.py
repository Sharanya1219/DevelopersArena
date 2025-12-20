# reports.py
"""
Generates monthly reports, category summaries, and text-based visualizations.
"""

from datetime import datetime
from typing import List, Dict
from expenses import Expense


# ---------------------------
# Helper Functions
# ---------------------------

def group_by_month(expenses: List[Expense]) -> Dict[str, List[Expense]]:
    """Return dict keyed by 'YYYY-MM' with lists of expenses."""
    grouped = {}
    for e in expenses:
        key = f"{e.date.year}-{e.date.month:02d}"
        grouped.setdefault(key, []).append(e)
    return grouped


def group_by_category(expenses: List[Expense]) -> Dict[str, float]:
    """Return dict category -> total amount."""
    totals = {}
    for e in expenses:
        totals[e.category] = totals.get(e.category, 0) + e.amount
    return totals


# ---------------------------
# Monthly Report
# ---------------------------

def generate_monthly_report(expenses: List[Expense], year: int, month: int) -> str:
    key = f"{year}-{month:02d}"
    groups = group_by_month(expenses)

    if key not in groups:
        return f"No expenses found for {key}."

    month_expenses = groups[key]
    total = sum(e.amount for e in month_expenses)
    category_totals = group_by_category(month_expenses)

    report = []
    report.append("=" * 40)
    report.append(f"   Monthly Report for {key}")
    report.append("=" * 40)
    report.append(f"Total Expenses: ₹{total:.2f}\n")

    report.append("Category Breakdown:")
    for cat, amt in category_totals.items():
        report.append(f"  - {cat}: ₹{amt:.2f}")

    report.append("\nDetailed Expenses:")
    for e in month_expenses:
        report.append(f"  {e.date} | ₹{e.amount:.2f} | {e.category} | {e.description}")

    report.append("=" * 40)
    return "\n".join(report)


# ---------------------------
# Trend Analysis
# ---------------------------

def generate_trend(expenses: List[Expense]) -> str:
    """Generate yearly trend summary."""
    if not expenses:
        return "No data available."

    grouped = group_by_month(expenses)
    keys = sorted(grouped.keys())

    report = []
    report.append("EXPENSE TREND (Month → Total)")
    report.append("=" * 40)

    for key in keys:
        total = sum(e.amount for e in grouped[key])
        report.append(f"{key}: ₹{total:.2f}")

    report.append("=" * 40)
    return "\n".join(report)


# ---------------------------
# Text Visualization
# ---------------------------

def category_bar_graph(expenses: List[Expense]) -> str:
    """Return simple text-based bar chart."""
    totals = group_by_category(expenses)
    if not totals:
        return "No data available."

    max_amt = max(totals.values())
    scale = max_amt / 40 if max_amt > 40 else 1

    graph = []
    graph.append("CATEGORY SPENDING BAR GRAPH")
    graph.append("=" * 40)

    for cat, amt in totals.items():
        bars = int(amt / scale)
        graph.append(f"{cat:15}: {'█' * bars} {amt:.2f}")

    graph.append("=" * 40)
    return "\n".join(graph)
