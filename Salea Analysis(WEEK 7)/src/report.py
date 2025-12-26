def export_report(df):
    df.to_csv("cleaned_sales_data.csv", index=False)
    print("📁 Cleaned data exported successfully!")
