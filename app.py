import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")

# --- Load data ---
@st.cache_data
def load_data():
    return pd.read_csv("cleaned_metadata_sample.csv")  # change if you saved with another name

df = load_data()

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers from the CORD-19 dataset.")

# --- Filters ---
years = sorted(df['year'].dropna().unique())
year_range = st.slider("Select year range", int(min(years)), int(max(years)), (2019, 2021))
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# --- Show sample ---
st.subheader("Sample Data")
st.dataframe(filtered_df[['title','journal','year','abstract_word_count']].head(20))

# --- Publications by Year ---
st.subheader("Publications by Year")
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
ax.set_title("Publications Over Time")
st.pyplot(fig)

# --- Top Journals ---
st.subheader("Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax)
ax.set_title("Top Publishing Journals")
st.pyplot(fig)

# --- Word Cloud of Titles ---
st.subheader("Word Cloud of Titles")
all_titles = " ".join(str(t) for t in filtered_df['title'].dropna())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_titles)
fig, ax = plt.subplots(figsize=(10,5))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)
