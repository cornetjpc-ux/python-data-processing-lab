# Python Data Processing Lab
 
This project demonstrates how to load, clean, transform, and analyze a CSV dataset using Python and Pandas.
 
## Project Goal
 
The goal of this lab is to build a simple data processing script that:
 
- Loads a CSV dataset
- Cleans missing and messy data
- Transforms data with new calculated columns
- Performs basic analysis
- Outputs business insights in the command line
- Saves a cleaned CSV file
 
## Dataset
 
The project uses a sample sales dataset with the following columns:
 
- order_id
- customer_name
- product_category
- quantity
- price
- order_date
- region
 
The dataset includes intentional data quality issues such as:
 
- Missing values
- Duplicate rows
- Extra spaces in text fields
- Invalid date values
 
## Project Files
 
```text
python-data-processing-lab/
│
├── output/
│   └── cleaned_sales_data.csv
├── sales_data.csv
├── data_processing.py
├── README.md
└── requirements.txt

Run the script:

python data_processing.py
What the Script Does
The script performs the following steps:

Loads the CSV dataset

Inspects the data

Cleans duplicate rows and missing values

Standardizes text fields

Converts dates into datetime format

Creates new columns:

total_sales

order_month

Performs basic analysis:

total revenue

average order value

total orders

sales by region

sales by category

Saves the cleaned dataset

Example Insights
The script outputs insights such as:

Total revenue

Average order value

Top-performing region

Top-performing product category

Skills Practiced
Python scripting

Pandas DataFrames

CSV loading

Data cleaning

Data transformation

GroupBy analysis

CLI output

Saving cleaned datasets

Future Improvements
Add charts

Add command-line arguments

Use a larger real-world dataset

Export insights to a text file

Convert the project into a Jupyter Notebook

Add automated tests

---
 
# Part 15: Optional Extension — Save Insights to a Text File
 
You can also save your insights to a text file.
 
Create an `insights.txt` file inside the `output` folder.
 
Add this function:
 
```python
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
Then add this inside main() after save_cleaned_data():

save_insights(transformed_df, "output/insights.txt")
Now your script will save:

output/insights.txt
This is a nice portfolio upgrade.
