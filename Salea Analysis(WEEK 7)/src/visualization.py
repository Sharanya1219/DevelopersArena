import matplotlib.pyplot as plt

def sales_trend(monthly_sales):
    monthly_sales.plot(kind='line', marker='o')
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.show()

def category_pie(df):
    df.groupby('Category')['TotalSales'].sum().plot(kind='pie', autopct='%1.1f%%')
    plt.title("Sales by Category")
    plt.ylabel("")
    plt.show()

def monthly_bar(monthly_sales):
    monthly_sales.plot(kind='bar')
    plt.title("Monthly Sales")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.show()
