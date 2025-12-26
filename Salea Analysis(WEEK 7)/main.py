from src.data_loader import load_data
from src.data_cleaning import clean_data
from src.analysis import *
from src.visualization import *
from src.report import export_report

def menu():
    print("\n📊 Sales Data Analysis Dashboard")
    print("1. Total Sales")
    print("2. Average Sale")
    print("3. Top Products")
    print("4. Monthly Sales Trend")
    print("5. Sales Growth Rate")
    print("6. Visualize Sales")
    print("7. Export Cleaned Data")
    print("0. Exit")

def main():
    df = load_data("data/sales_data.csv")
    df = clean_data(df)

    while True:
        menu()
        choice = input("Enter choice: ")

        if choice == "1":
            print("Total Sales:", total_sales(df))
        elif choice == "2":
            print("Average Sale:", average_sale(df))
        elif choice == "3":
            print(top_products(df))
        elif choice == "4":
            print(monthly_sales(df))
        elif choice == "5":
            print(sales_growth(df))
        elif choice == "6":
            ms = monthly_sales(df)
            sales_trend(ms)
            category_pie(df)
            monthly_bar(ms)
        elif choice == "7":
            export_report(df)
        elif choice == "0":
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice")

if __name__ == "__main__":
    main()
