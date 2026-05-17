import feedparser
import pandas as pd
import os

# Example: Moneycontrol RSS feed
rss_url = "https://www.moneycontrol.com/rss/MCtopnews.xml"

feed = feedparser.parse(rss_url)

articles = []
for entry in feed.entries:
    articles.append({
        "title": entry.title,
        "link": entry.link,
        "published": entry.get("published", "")
    })

df = pd.DataFrame(articles)
print(df.head())

# Save for downstream testing
#df.to_csv("rss_output.csv", index=False)

os.makedirs("C:/Users/DC/QuantStream/outputdata", exist_ok=True)
df.to_csv("C:/Users/DC/QuantStream/outputdata/rss_output.csv", index=False)
print("File saved at:", os.path.abspath("C:/Users/DC/QuantStream/outputdata/rss_output.csv"))
