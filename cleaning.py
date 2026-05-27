import pandas as pd

# Load dataset
df = pd.read_excel("sample_-_superstore (1).xls")

print("ORIGINAL DATASET SHAPE")
print(df.shape)

print("\n---------------------------\n")

# Check missing values
print("MISSING VALUES")
print(df.isnull().sum())

print("\n---------------------------\n")

# Remove missing values
df.dropna(inplace=True)

print("MISSING VALUES REMOVED")

print("\n---------------------------\n")

# Remove duplicate rows
df.drop_duplicates(inplace=True)

print("DUPLICATE ROWS REMOVED")

print("\n---------------------------\n")

# Final dataset shape
print("FINAL DATASET SHAPE")
print(df.shape)

print("\n---------------------------\n")

# Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

print("CLEANED DATASET SAVED SUCCESSFULLY")