import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("quotes_dataset.csv")

#Top Authors Visualization
author_counts = df["Author"].value_counts().head(10)

plt.figure()
author_counts.plot(kind="bar")

plt.title("Top 10 Authors by Number of Quotes")
plt.xlabel("Author")
plt.ylabel("Number of Quotes")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

#Most Common Tags
all_tags = df["Tags"].str.split(", ").explode()

tag_counts = all_tags.value_counts().head(10)

plt.figure()
tag_counts.plot(kind="bar")

plt.title("Top 10 Most Common Tags")
plt.xlabel("Tags")
plt.ylabel("Frequency")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

#Quote Length Distribution
df["Quote_Length"] = df["Quote"].apply(len)

plt.figure()
plt.hist(df["Quote_Length"])

plt.title("Distribution of Quote Lengths")
plt.xlabel("Length of Quote")
plt.ylabel("Frequency")

plt.tight_layout()

plt.show()