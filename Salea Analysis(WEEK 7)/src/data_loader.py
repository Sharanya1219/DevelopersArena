import pandas as pd

def load_data(filepath):
    df = pd.read_csv(filepath)
    print("\n✅ Data Loaded Successfully\n")
    print(df.head())
    print("\nDataset Info:")
    print(df.info())
    return df
