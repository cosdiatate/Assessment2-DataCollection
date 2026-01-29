#PART B
#=====================================
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as sm
#=====================================
def part_b():
    df = pd.read_csv(
        r"C:\Users\kelly\Documents\TatianeDias\estudos\DataAnalystNZSE\GDD604 - Data Collection and Analysis\Assessment-2\after_clean_output_file.csv"
    )
 # Quickly overview the dataset:
    # Quickly overview the dataset:
    print(df.head())
    print("\n")
    print("\nShape:", df.shape)
    print("\nInfo:")
    print(df.info())
# Choose a categorical variable: here “Product_Category”
    # Filter conditions the sales over $150
    df_filtered = df[df['Sales'] > 150]
    print("Filter dataset (Sales > 150) — first 10 rows:")
    print(df_filtered.head(10))

    # Group by the "Product_Category" column
    grouped = df_filtered.groupby('Product_Category')

    # Calculate summary statistics
    summary_stats = grouped.agg(
        mean_sales=('Sales', 'mean'),
        median_sales=('Sales', 'median'),
        total_profit=('Profit', 'sum'),
        count_transactions=('Sales', 'count')
    ).reset_index()

    # Print the summary statistics
    print("Summary statistics by Product_Category:")
    print(summary_stats)

    # select numeric columns to examine
    numeric_cols = ['Sales', 'Profit', 'Discount']
    corr_matrix = df_filtered[numeric_cols].corr(method='pearson')  # or method='spearman'
    print("Correlation matrix:")
    print(corr_matrix)
    print("\n")


    # Descriptive statistics
    print(df_filtered[['Sales', 'Profit', 'Discount']].describe())

    # Visualization examples:
    # 1) Histogram of Sales
    plt.figure()
    sns.histplot(df_filtered['Sales'], bins=30, kde=True)
    plt.title('Distribution of Sales')
    plt.xlabel('Sales')
    plt.ylabel('Frequency')
    plt.show()

    # 2) Boxplot of Profit by Product_Category
    plt.figure(figsize=(10,6))
    sns.boxplot(x='Product_Category', y='Profit', data=df_filtered)
    plt.xticks(rotation=45)
    plt.title('Profit distribution by Product Category')
    plt.show()

    # 3) Scatter plot Sales vs Profit
    plt.figure()
    sns.scatterplot(x='Sales', y='Profit', data=df_filtered)
    plt.title('Sales vs Profit')
    plt.xlabel('Sales')
    plt.ylabel('Profit')
    plt.show()

    #Assuming df_filtered is defined(filtered dataset)
    X = df_filtered[['Sales', 'Discount']]  # independent variables
    y = df_filtered['Profit']  # dependent variable

    # Add constant term
    X = sm.add_constant(X)

    model = sm.OLS(y, X).fit()
    print(model.summary())

    # Print key coefficients & p-values
    coef_sales = model.params['Sales']
    coef_discount = model.params['Discount']
    p_sales = model.pvalues['Sales']
    p_discount = model.pvalues['Discount']
    r2 = model.rsquared

    print(f"Coefficient for Sales     : {coef_sales:.2f} (p = {p_sales:.4f})")
    print(f"Coefficient for Discount  : {coef_discount:.2f} (p = {p_discount:.4f})")
    print(f"R-squared (model explains): {r2 * 100:.1f}%")


if __name__ == "__main__":
    part_b()