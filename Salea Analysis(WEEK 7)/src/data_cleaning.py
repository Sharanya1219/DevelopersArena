import pandas as pd

def clean_data(df):
    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)

    df['Date'] = pd.to_datetime(df['Date'])
    df['Quantity'] = df['Quantity'].astype(int)
    df['Price'] = df['Price'].astype(float)

    df['TotalSales'] = df['Quantity'] * df['Price']
    return df
