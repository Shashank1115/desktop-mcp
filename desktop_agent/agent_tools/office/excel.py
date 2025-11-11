# agent_tools/office/excel.py
import pandas as pd

def calculate_excel_column_total(path: str, column_name: str, sheet_name: str = 0):
    """
    Reads an Excel file and calculates the sum of a specified column.
    """
    try:
        # Read the excel file
        df = pd.read_excel(path, sheet_name=sheet_name)

        # Check if the column exists
        if column_name not in df.columns:
            return f"Error: Column '{column_name}' not found. Available columns are: {list(df.columns)}"

        # Convert column to numeric, ignoring errors
        numeric_column = pd.to_numeric(df[column_name], errors='coerce').fillna(0)
        
        # Calculate the sum
        total = numeric_column.sum()
        
        return f"The total of the '{column_name}' column is: {total}"

    except FileNotFoundError:
        return f"Error: The file '{path}' was not found."
    except Exception as e:
        return f"Error processing Excel file: {str(e)}"