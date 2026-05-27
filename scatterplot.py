import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("cleaned_data.csv")

# Create scatter plot
plt.figure(figsize=(8,5))

plt.scatter(df['Sales'], df['Profit'])

plt.xlabel("Sales")
plt.ylabel("Profit")

plt.title("Sales vs Profit")

plt.show()