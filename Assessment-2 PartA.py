#PART A
#=====================================
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
#=====================================
def part_a():
    df = pd.read_csv(
        r"C:\Users\kelly\Documents\TatianeDias\estudos\DataAnalystNZSE\GDD604 - Data Collection and Analysis\Assessment-2\dataset_option2_E-commerce Dataset.csv"
    )

    # Quickly overview the dataset:
    print(df.head())
    print("\n")
    print(df.tail())  # default last 5 rows
    print("\nShape:", df.shape)
    print("\nInfo:")
    print(df.info())

    # Missing Values
    print("Duplicate rows (before):", df.duplicated().sum())
    df = df.drop_duplicates()
    print("Duplicate after:", df.duplicated().sum())

    print("\nMissing values before cleaning:")
    print(df.isnull().sum())
    df = df.dropna(how="all")

    print("\nMissing values after cleaning:")
    df = df.ffill()
    print(df.isnull().sum())

    # Choose only specific columns
    cols_to_keep = [
        'Order_Date',
        'Customer_Id',
        'Gender',
        'Product_Category',
        'Product',
        'Sales',
        'Discount',
        'Profit'
    ]
    df = df[cols_to_keep].copy()

    # Convert Order_Date to datetime.
    df['Order_Date'] = pd.to_datetime(df['Order_Date'], dayfirst=True, errors='coerce')


    # The lowest sales first (ascending)
    df_sorted_asc = df.sort_values(by='Sales', ascending=True, inplace=False)
    print("Top 10 orders by Sales (lowest first):")
    print(df_sorted_asc.head(10))

    #Filter conditions the sales over $150
    df_filtered = df[df['Sales'] > 150]
    print("Filter dataset (Sales > 150) — first 10 rows:")
    print(df_filtered.head(10))

    #Create a new column
    df_filtered['Profit_Ratio'] = df_filtered['Profit'] / ( df_filtered['Sales'] * (1 - df_filtered['Discount']) )
    print(df_filtered[['Profit_Ratio']])

    output_cleaned_file = r"C:\Users\kelly\Documents\TatianeDias\estudos\DataAnalystNZSE\GDD604 - Data Collection and Analysis\Assessment-2\after_clean_output_file.csv"
    df.to_csv(output_cleaned_file, index=False)
    print("Exported general cleaned file", output_cleaned_file)

    #Aggregate by categorical column Product_Category
    aggregate_df = df_filtered.groupby('Product_Category').agg(
        total_sales=('Sales', 'sum'),
        avg_profit_ratio=('Profit_Ratio', 'mean'),
        transaction_count=('Sales', 'count')).reset_index()

    print("\nAggregated data by Product_Category:")
    print(aggregate_df.head())
    print("\n")

    output_file = r"C:\Users\kelly\Documents\TatianeDias\estudos\DataAnalystNZSE\GDD604 - Data Collection and Analysis\Assessment-2\aggregated_transactions_output_file.csv"
    aggregate_df.to_csv(output_file, index=False)
    print("Exported aggregated dataset to:", output_file)

if __name__ == "__main__":
    part_a()
