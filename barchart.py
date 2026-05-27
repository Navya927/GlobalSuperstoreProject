import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("cleaned_data.csv")

# Create bar chart
plt.figure(figsize=(8,5))

sns.countplot(x='Category', data=df)

plt.title("Category Count")

plt.show()