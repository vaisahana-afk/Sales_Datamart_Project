import pandas as pd

file_path = r"C:\Users\Durga\PycharmProjects\Sales_Datamart_Project\src-1\students_license_test_2025-10-21.csv"

# Try reading as Excel
try:
    df = pd.read_excel(file_path)
except Exception as e:
    print("Error reading as Excel:", e)
    exit()

# Clean column names
df.columns = df.columns.str.strip()

# Print Name and Remarks columns if they exist
if {'name', 'remarks'}.issubset(df.columns):
    print(df[['name', 'remarks']])
else:
    print("Error: Columns 'name' and/or 'remarks' not found in the file.")
    print("Available columns:", list(df.columns))






