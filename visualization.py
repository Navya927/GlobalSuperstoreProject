import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("cleaned_data.csv")

# --------------------------------
# HISTOGRAM
# --------------------------------

plt.figure(1, figsize=(8,5))

plt.hist(df['Sales'], bins=20)

plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")

# --------------------------------
# BAR CHART
# --------------------------------

plt.figure(2, figsize=(8,5))

sns.countplot(x='Category', data=df)

plt.title("Category Count")

# --------------------------------
# SCATTER PLOT
# --------------------------------

plt.figure(3, figsize=(8,5))

plt.scatter(df['Sales'], df['Profit'])

plt.xlabel("Sales")
plt.ylabel("Profit")

plt.title("Sales vs Profit")

# --------------------------------
# HEATMAP
# --------------------------------

plt.figure(4, figsize=(10,6))

sns.heatmap(df.corr(numeric_only=True), annot=True)

plt.title("Correlation Heatmap")

# --------------------------------
# SHOW ALL FIGURES TOGETHER
# --------------------------------

plt.show()