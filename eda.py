import pandas as pd
#load dataset
df = pd.read_csv("quotes_dataset.csv")
print(df.head())

#Understand Data Structure
print(df.info())

#Basic Statistics
print(df.describe())

#Find Most Frequent Authors
author_counts = df["Author"].value_counts()
print(author_counts.head())

#Analyze Tags
all_tags = df["Tags"].str.split(", ").explode()
tag_counts = all_tags.value_counts()
print(tag_counts.head())

#Check Data Issues
print(df.isnull().sum())

#Add New Feature
df["Quote_Length"] = df["Quote"].apply(len)
print(df.head())