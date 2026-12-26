import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

#Loading data by URL
df = pd.read_csv(r"https://raw.githubusercontent.com/riodev1310/rio_datasets/refs/heads/main/movies.csv")
# print(df.info)
#Columns
headers = df.head(0)

#Data structure overview
# print("Columns : ",headers)

#The first 5 rows
# print("The first 5 rows : ",df.head())

# Basic descriptive statistics for the ENTIRE dataframe
# print("Descriptive statistics :",df.describe(include="all"))

#Create a new column revenue
df["revenue"] = df["gross"] - df["budget"]
# print(df[["gross", "budget", "revenue"]].head())

#Create a new column named "percentage_profit" 
df["percentage_profit"] = df["revenue"] / df["gross"] * 100
# print(df[["gross", "budget", "percentage_profit"]].head())

#Create a new column high_budget_movie
df["high_budget_movie"] = df["budget"] > 100_000_000
# print(df[["budget", "high_budget_movie"]].head())

# Create a new column successful_movie
df["successful_movie"] = df["percentage_profit"] > 50
# print(df[["percentage_profit", "successful_movie"]].head())

# Add a new column named "high_rated_movie" to the dataframe
df["high_rated_movie"] = df["score"] > 8
# print(df[["score", "high_rated_movie"]].head())

#Create a new column is_new_release
df["is_new_release"] = df["year"] > 2020
# print(df[["year", "is_new_release"]].head())

#Create a new column is_long_movie
df["is_long_movie"] = df["runtime"] > 150
# print(df[["runtime", "is_long_movie"]].head())

#Age of Movies
df["age"] = 2026 - df["year"]
# print(df[["year", "age"]].head())

# Create a new DataFrame named top10_movies
top10_movies = df.sort_values(by="score", ascending=False).head(10)

# Output them after (entire dataframe)

# print(df)
# print("Top 10 highest-rated movies:",top10_movies)

#Create a new DataFrame named successful_movies
successful_movies = df[df["successful_movie"] == True]
# print(successful_movies.head())

#Remove the column successful_movie
successful_movies = successful_movies.drop(columns=["successful_movie"])
# print(successful_movies.head())

#Create a new DataFrame named sci_fi_blockbusters
sci_fi_blockbusters = df[(df["genre"] == "Sci-Fi") & (df["gross"] > 150_000_000)]
# print(sci_fi_blockbusters.head())

#Create a new DataFrame containing movies released in June, July, or August
summer_movies = df[
    df["released"]
    .astype(str)
    .str.startswith(("June", "July", "August"))
].copy()

# print(summer_movies[["name", "released"]].head())

#A vertical bar chart to compare the top 10 movies by revenue.
top10_revenue = df.nlargest(10, "revenue")

fig, ax = plt.subplots(figsize=(12, 6))
ax.bar(top10_revenue["name"], top10_revenue["revenue"])

ax.set_title("Top 10 Movies by Revenue")
ax.set_xlabel("Movie Title")
ax.set_ylabel("Revenue")

fig.tight_layout()
st.pyplot(fig)

#Rank the top 5 genres using a horizontal bar chart.
top5_genres = (
    df.groupby("genre")["percentage_profit"]
    .mean()
    .nlargest(5)
    .sort_values(ascending=True)  # Sắp xếp tăng dần để giá trị cao nhất nằm ở trên cùng trên plt.barh()
)

fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(top5_genres.index, top5_genres.values)

ax.set_title("Top 5 Genres by Average Percentage Profit")
ax.set_xlabel("Average Percentage Profit (%)")
ax.set_ylabel("Genre")

fig.tight_layout()
st.pyplot(fig)

#Use a line chart to visualize the average movie score change over the years
yearly_avg_score = df.groupby("year")["score"].mean().dropna()

fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(
    yearly_avg_score.index,
    yearly_avg_score.values,
    marker="o",
    linestyle="-",)
    
ax.set_title("Average Movie Score Over the Years")
ax.set_xlabel("Year")
ax.set_ylabel("Average Score")
plt.xticks(rotation=45, ha="right")
ax.grid(True)

fig.tight_layout()
st.pyplot(fig)

#Use a pie chart to display the proportion of the top 5 most common genres
top5_genre_counts = df["genre"].value_counts().head(5)
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B3", "#CCB974"]

fig, ax = plt.subplots(figsize=(8, 8))
ax.pie(
    top5_genre_counts.values,
    labels=top5_genre_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=colors,)

plt.axis("equal")
ax.set_title("Top 5 Most Common Movie Genres")

fig.tight_layout()

st.pyplot(fig)

#Use a scatter plot to explore this relationship, with point sizes based on the movie’s score.
fig, ax = plt.subplots(figsize=(11, 6))

scatter = ax.scatter(
    df["budget"],
    df["revenue"],
    s=df["score"] * 10,
    c=df["percentage_profit"],
    cmap="viridis",
    alpha=0.5,
)

cbar = fig.colorbar(scatter, ax=ax)
cbar.set_label("Percentage Profit (%)")

ax.set_title("Movie Budget vs. Revenue (Size by Score, Color by % Profit)")
ax.set_xlabel("Budget")
ax.set_ylabel("Revenue")
ax.grid(True)

fig.tight_layout()
st.pyplot(fig)