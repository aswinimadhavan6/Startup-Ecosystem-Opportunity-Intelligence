import requests
import pandas as pd

# GDELT API URL
url = "https://api.gdeltproject.org/api/v2/doc/doc"

# Parameters
params = {
    "query": "startup OR funding OR investment",
    "mode": "ArtList",
    "format": "json",
    "maxrecords": 100
}

print("Fetching data from GDELT...")

response = requests.get(url, params=params)

if response.status_code == 200:
    data = response.json()

    articles = data.get("articles", [])

    records = []

    for article in articles:
        records.append({
            "Title": article.get("title"),
            "Source": article.get("sourceCommonName"),
            "Date": article.get("seendate"),
            "URL": article.get("url"),
            "Language": article.get("language")
        })

    df = pd.DataFrame(records)

    df.to_csv("data/raw/startup_news.csv", index=False)

    print("Data saved successfully!")
    print(df.head())

else:
    print("Error:", response.status_code)