import pandas as pd
import matplotlib.pyplot as plt

# Load processed startup dataset
df = pd.read_csv("data/processed/startup_news.csv")

print("Dataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nColumns:")
print(df.columns)
print("\nCategory Counts:")
print(df["category"].value_counts())

# Category Distribution
plt.figure(figsize=(10,5))
df["category"].value_counts().plot(kind="bar")
plt.title("Startup News Category Distribution")
plt.xlabel("Category")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("images/category_distribution.png")

plt.show()