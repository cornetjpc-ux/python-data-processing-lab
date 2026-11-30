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