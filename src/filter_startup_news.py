import pandas as pd

print("Loading dataset...")

df = pd.read_csv("data/raw/data.csv")

print("Dataset loaded!")

keywords = [
    "startup",
    "funding",
    "investment",
    "venture",
    "unicorn",
    "accelerator",
    "incubator",
    "seed funding",
    "angel investor",
    "ipo"
]

df["combined_text"] = (
    df["title"].fillna("") + " " +
    df["description"].fillna("") + " " +
    df["content"].fillna("")
)

startup_df = df[
    df["combined_text"].str.contains("|".join(keywords), case=False, na=False)
]

print("Original Dataset:", df.shape)
print("Filtered Dataset:", startup_df.shape)

startup_df.to_csv("data/processed/startup_news.csv", index=False)

print("startup_news.csv saved successfully!")