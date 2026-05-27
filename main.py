import pandas as pd

# Load Excel dataset
df = pd.read_excel("sample_-_superstore (1).xls")

# Display first 5 rows
print("FIRST 5 ROWS OF DATASET")
print(df.head())

print("\n---------------------------\n")

# Dataset information
print("DATASET INFORMATION")
print(df.info())

print("\n---------------------------\n")

# Statistical summary
print("STATISTICAL SUMMARY")
print(df.describe())

print("\n---------------------------\n")

# Dataset shape
print("NUMBER OF ROWS AND COLUMNS")
print(df.shape)

print("\n---------------------------\n")

# Column names
print("COLUMN NAMES")
print(df.columns)