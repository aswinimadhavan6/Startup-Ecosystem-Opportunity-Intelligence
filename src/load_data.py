import pandas as pd

# Read the dataset
df = pd.read_csv("data/raw/data.csv")

# Show basic information
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nInformation:")
print(df.info())