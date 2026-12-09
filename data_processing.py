import argparse

import pandas as pd
 
 
def load_data(file_path):
    """
    Load a CSV file into a Pandas DataFrame.
    """
    df = pd.read_csv(file_path)
    return df
 
 
def inspect_data(df):
    """
    Display basic information about the dataset.
    """
    print("\n--- Dataset Preview ---")
    print(df.head())
 
    print("\n--- Dataset Shape ---")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")
 
    print("\n--- Column Names ---")
    print(df.columns.tolist())
 
    print("\n--- Missing Values ---")
    print(df.isnull().sum())
 
    print("\n--- Data Types ---")
    print(df.dtypes)
 
 
def clean_data(df):
    """
    Clean the sales dataset.
    """
    cleaned_df = df.copy()
 
    # Standardize column names
    cleaned_df.columns = cleaned_df.columns.str.strip().str.lower().str.replace(" ", "_")
 
    # Remove duplicate rows
    cleaned_df = cleaned_df.drop_duplicates()
 
    # Clean text columns
    cleaned_df["customer_name"] = cleaned_df["customer_name"].str.strip()
    cleaned_df["product_category"] = cleaned_df["product_category"].str.strip()
    cleaned_df["region"] = cleaned_df["region"].str.strip()
 
    # Convert quantity and price to numeric values
    cleaned_df["quantity"] = pd.to_numeric(cleaned_df["quantity"], errors="coerce")
    cleaned_df["price"] = pd.to_numeric(cleaned_df["price"], errors="coerce")
 
    # Fill missing quantity with 1
    cleaned_df["quantity"] = cleaned_df["quantity"].fillna(1)
 
    # Fill missing price with median price
    median_price = cleaned_df["price"].median()
    cleaned_df["price"] = cleaned_df["price"].fillna(median_price)
 
    # Convert order_date to datetime
    cleaned_df["order_date"] = pd.to_datetime(cleaned_df["order_date"], errors="coerce")
 
    # Remove rows with invalid dates
    cleaned_df = cleaned_df.dropna(subset=["order_date"])
 
    return cleaned_df
 
 
def transform_data(df):
    """
    Add useful calculated columns to the dataset.
    """
    transformed_df = df.copy()
 
    transformed_df["total_sales"] = transformed_df["quantity"] * transformed_df["price"]
    transformed_df["order_month"] = transformed_df["order_date"].dt.to_period("M").astype(str)
 
    return transformed_df
 
 
def analyze_data(df):
    """
    Perform basic analysis and print insights.
    """
    total_revenue = df["total_sales"].sum()
    average_order_value = df["total_sales"].mean()
    total_orders = df["order_id"].nunique()
 
    sales_by_region = df.groupby("region")["total_sales"].sum().sort_values(ascending=False)
    sales_by_category = df.groupby("product_category")["total_sales"].sum().sort_values(ascending=False)
 
    top_region = sales_by_region.idxmax()
    top_category = sales_by_category.idxmax()
 
    print("\n--- Business Insights ---")
    print(f"Total Orders: {total_orders}")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Average Order Value: ${average_order_value:,.2f}")
 
    print("\n--- Sales by Region ---")
    print(sales_by_region)
 
    print("\n--- Sales by Product Category ---")
    print(sales_by_category)
 
    print("\n--- Key Insights ---")
    print(f"The top-performing region is {top_region}.")
    print(f"The top-performing product category is {top_category}.")
 
 
def save_cleaned_data(df, output_path):
    """
    Save the cleaned and transformed dataset to a CSV file.
    """
    df.to_csv(output_path, index=False)
    print(f"\nCleaned dataset saved to: {output_path}")

def save_insights(df, output_path):
    """
    Save business insights to a text file.
    """
    total_revenue = df["total_sales"].sum()
    average_order_value = df["total_sales"].mean()
    total_orders = df["order_id"].nunique()
 
    sales_by_region = df.groupby("region")["total_sales"].sum().sort_values(ascending=False)
    sales_by_category = df.groupby("product_category")["total_sales"].sum().sort_values(ascending=False)
 
    with open(output_path, "w") as file:
        file.write("Business Insights\n")
        file.write("=================\n\n")
        file.write(f"Total Orders: {total_orders}\n")
        file.write(f"Total Revenue: ${total_revenue:,.2f}\n")
        file.write(f"Average Order Value: ${average_order_value:,.2f}\n\n")
 
        file.write("Sales by Region:\n")
        file.write(sales_by_region.to_string())
        file.write("\n\n")
 
        file.write("Sales by Product Category:\n")
        file.write(sales_by_category.to_string())
        file.write("\n")

def save_insights(df, output_path):
    """
    Save business insights to a text file.
    """
    total_revenue = df["total_sales"].sum()
    average_order_value = df["total_sales"].mean()
    total_orders = df["order_id"].nunique()
 
    sales_by_region = df.groupby("region")["total_sales"].sum().sort_values(ascending=False)
    sales_by_category = df.groupby("product_category")["total_sales"].sum().sort_values(ascending=False)
 
    with open(output_path, "w") as file:
        file.write("Business Insights\n")
        file.write("=================\n\n")
        file.write(f"Total Orders: {total_orders}\n")
        file.write(f"Total Revenue: ${total_revenue:,.2f}\n")
        file.write(f"Average Order Value: ${average_order_value:,.2f}\n\n")
 
        file.write("Sales by Region:\n")
        file.write(sales_by_region.to_string())
        file.write("\n\n")
 
        file.write("Sales by Product Category:\n")
        file.write(sales_by_category.to_string())
        file.write("\n") 
 
def main():
    parser = argparse.ArgumentParser(description="Clean and analyze a sales CSV dataset.")
    parser.add_argument("--input", default="sales_data.csv", help="Path to input CSV file")
    parser.add_argument("--output", default="output/cleaned_sales_data.csv", help="Path to output cleaned CSV file")
 
    args = parser.parse_args()
 
    df = load_data(args.input)
 
    print("Dataset loaded successfully!")
 
    print("\nBefore cleaning:")
    inspect_data(df)
 
    cleaned_df = clean_data(df)
 
    print("\nAfter cleaning:")
    inspect_data(cleaned_df)
 
    transformed_df = transform_data(cleaned_df)
 
    print("\nAfter transformation:")
    print(transformed_df.head())
 
    analyze_data(transformed_df)
 
    save_cleaned_data(transformed_df, args.output)
    save_insights(transformed_df, "output/insights.txt")
 
 
if __name__ == "__main__":
    main()