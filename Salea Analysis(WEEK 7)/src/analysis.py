import pandas as pd

def total_sales(df):
    return df['TotalSales'].sum()

def average_sale(df):
    return df['TotalSales'].mean()

def top_products(df, n=5):
    return (
        df.groupby('Product')['TotalSales']
        .sum()
        .sort_values(ascending=False)
        .head(n)
        .reset_index()
    )




def monthly_sales(df):
    df['Month'] = df['Date'].dt.to_period('M')
    return df.groupby('Month')['TotalSales'].sum()

def sales_growth(df):
    monthly = monthly_sales(df)
    return monthly.pct_change() * 100
