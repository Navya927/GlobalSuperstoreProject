import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_data.csv")

# Display all column names
print("COLUMN NAMES")
print(df.columns)

print("\n---------------------------\n")

# Total sales
print("TOTAL SALES")
print(df['Sales'].sum())

print("\n---------------------------\n")

# Average sales
print("AVERAGE SALES")
print(df['Sales'].mean())

print("\n---------------------------\n")

# Maximum sales
print("MAXIMUM SALES")
print(df['Sales'].max())

print("\n---------------------------\n")

# Minimum sales
print("MINIMUM SALES")
print(df['Sales'].min())

print("\n---------------------------\n")

# Category counts
print("CATEGORY COUNTS")
print(df['Category'].value_counts())

print("\n---------------------------\n")

# Region wise sales
print("REGION WISE SALES")

region_sales = df.groupby('Region')['Sales'].sum()

print(region_sales.sort_values(ascending=False))