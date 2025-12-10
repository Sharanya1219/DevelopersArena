# main.py
"""
Main application: menu system, user interaction, validation, search, reports,
backup, CSV import/export, and full integration of all modules.
"""

from expenses import ExpenseManager
from file_handler import (
    load_expenses,
    save_expenses,
    create_backup,
    export_csv,
    import_csv,
)
from reports import (
    generate_monthly_report,
    generate_trend,
    category_bar_graph,
)


def input_expense_data():
    """Prompt user for new expense details with validation."""
    from utils import parse_date, is_valid_amount

    while True:
        try:
            date_str = input("Enter date (YYYY-MM-DD): ").strip()
            date = parse_date(date_str)
            break
        except Exception:
            print("❌ Invalid date format.")

    while True:
        amount_str = input("Enter amount: ").strip()
        if is_valid_amount(amount_str):
            amount = float(amount_str)
            break
        print("❌ Amount must be a positive number.")

    category = input("Enter category (Food, Travel, Bills, etc.): ").strip()
    description = input("Enter description: ").strip()

    return date, amount, category, description


def menu():
    print("\n" + "=" * 50)
    print("     PERSONAL FINANCE TRACKER")
    print("=" * 50)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expenses")
    print("4. Monthly Report")
    print("5. Trend Analysis")
    print("6. Category Visualization")
    print("7. Export CSV")
    print("8. Import CSV")
    print("9. Create Backup")
    print("10. Save & Exit")
    print("=" * 50)


def main():
    manager = ExpenseManager()

    # Load existing data
    existing = load_expenses()
    for e in existing:
        manager.add_expense(e)

    print("📌 Loaded", len(existing), "expenses.")

    while True:
        menu()
        choice = input("Choose an option: ").strip()

        # -------------------------
        # 1. ADD EXPENSE
        # -------------------------
        if choice == "1":
            date, amount, category, description = input_expense_data()
            manager.add_expense_from_user(date, amount, category, description)
            print("✅ Expense added.")

        # -------------------------
        # 2. VIEW ALL EXPENSES
        # -------------------------
        elif choice == "2":
            for e in manager.get_all_expenses():
                print(e)

        # -------------------------
        # 3. SEARCH EXPENSES
        # -------------------------
        elif choice == "3":
            keyword = input("Enter keyword (amount/category/description): ").strip()
            results = manager.search(keyword)
            if not results:
                print("No results found.")
            else:
                for r in results:
                    print(r)

        # -------------------------
        # 4. MONTHLY REPORT
        # -------------------------
        elif choice == "4":
            y = int(input("Enter year (YYYY): "))
            m = int(input("Enter month (1-12): "))
            print(generate_monthly_report(manager.get_all_expenses(), y, m))

        # -------------------------
        # 5. TREND ANALYSIS
        # -------------------------
        elif choice == "5":
            print(generate_trend(manager.get_all_expenses()))

        # -------------------------
        # 6. CATEGORY GRAPH
        # -------------------------
        elif choice == "6":
            print(category_bar_graph(manager.get_all_expenses()))

        # -------------------------
        # 7. EXPORT CSV
        # -------------------------
        elif choice == "7":
            path = input("Enter CSV export path (e.g., expenses.csv): ")
            print(export_csv(path))

        # -------------------------
        # 8. IMPORT CSV
        # -------------------------
        elif choice == "8":
            path = input("Enter CSV import path: ")
            print(import_csv(path))

        # -------------------------
        # 9. BACKUP
        # -------------------------
        elif choice == "9":
            print(create_backup())

        # -------------------------
        # 10. SAVE & EXIT
        # -------------------------
        elif choice == "10":
            save_expenses(manager.get_all_expenses())
            print("💾 Data saved. Exiting...")
            break

        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
