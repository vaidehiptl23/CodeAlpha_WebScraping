import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "http://quotes.toscrape.com/page/{}/"

all_quotes = []
all_authors = []
all_tags = []

# Loop through multiple pages
for page in range(1, 6):
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text
        tags = [tag.text for tag in quote.find_all("a", class_="tag")]

        all_quotes.append(text)
        all_authors.append(author)
        all_tags.append(", ".join(tags))

# Create dataset
df = pd.DataFrame({
    "Quote": all_quotes,
    "Author": all_authors,
    "Tags": all_tags
})

# Save file
df.to_csv("quotes_dataset.csv", index=False)

print("✅ Dataset created successfully!")