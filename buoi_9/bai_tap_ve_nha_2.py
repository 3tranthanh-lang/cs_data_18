print("NBA 1985 Data Analysis")
#1.Data loading & overview
# Data loading

import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

df = pd.read_csv("https://raw.githubusercontent.com/riodev1310/rio_datasets/refs/heads/main/nba_player_stats_1985.csv")
# df.info()

#The first sight
#Columns 
headers=df.head(0)
print(headers)

#Data structure overview
print(df.columns.to_list())
# print(headers)

#The first 5 rows
# print(df.head())

#Basic descriptive statistics
# print("Descriptive statistics :",df.describe(include="all"))

#Calculations
#Field goal accuracy
field_goal_perc = df['FG'].sum() / df['FGA'].sum() * 100
print("Field_goal_perc (average):" , field_goal_perc)

#Field goal accuracy only for Michael Jordan
mj_df = df[df['Player'] == 'Michael Jordan*']

mj_field_goal_perc = mj_df['FG'].sum() / mj_df['FGA'].sum() * 100
print("Michael Jordan's field_goal_perc:" , float(mj_field_goal_perc))

#Field goals per game

field_goals_per_game = df['FG'].sum()/ df['G'].sum()
print("Field_goals_per_game (average):" , field_goals_per_game)

#Field goal accuracy only for Michael Jordan
mj_field_goals_per_game = mj_df['FG'].sum() / mj_df['G'].sum()
print("Michael Jordan's field_goals_per_game:" , float(mj_field_goals_per_game))

#Add the column 'Total Points'
df["total_points"]= df["FG"] *2 + df["FT"]
# print(df.head())

#Statistics on the top 25% by total points?
ft_top_25perc = df.sort_values(by="total_points",ascending=False).head(int(round(len(df) * 0.25)))
# print(ft_top_25perc.describe())

#Who are the top 10 players
top_10_players = df.nlargest(10, 'total_points')

# plt.figure(figsize = (12,6))
# plt.bar(top_10_players["Player"],top_10_players["total_points"])
# plt.xticks(rotation=45, ha='right')

# plt.title("Top 10 player")
# plt.xlabel("Player")
# plt.ylabel("Total Points")

# plt.show()

# Which players have the highest field goal accuracy?
df["field_goal_accuracy"] = df["FG"] / df["FGA"] * 100
df_filtered = df[df["FGA"] > 50]
df_filtered.sort_values("field_goal_accuracy", ascending=True)

top_10_hga_player  = df.nlargest(10, 'field_goal_accuracy')

# plt.figure(figsize=(12,6))
# plt.barh(top_10_hga_player["field_goal_accuracy"],top_10_hga_player["Player"])
# plt.title("Top 10 highest goal accuracy")
# plt.xlabel("Accuracy percentage")
# plt.ylabel("Player names")

# plt.show()

#How does Michael Jordan’s points per game change across seasons?

df["points_per_game"] =  df["PTS"] / df["G"] 
mj_points = df[df["Player"]=="Michael Jordan*"]
# x_col = "Season" if "Season" in mj_points.columns else mj_points.index

# #plt.plot(mj_points.index,mj_points["points_per_game"])
# plt.plot(x_col, mj_points["points_per_game"], marker="o")

# plt.title("Michael Jordan’s points per game")
# plt.xlabel("Index")
# plt.ylabel("Points per game")
# plt.show()

# What is the distribution of points 
df["total_points"]= df['2P'] * 2 + df['3P'] * 3 + df['FT']
# 1. Tính tổng điểm cho từng loại trên toàn bộ giải đấu
two_pt_total = (df["2P"] * 2).sum()
three_pt_total = (df["3P"] * 3).sum()
ft_total = df["FT"].sum()

# 2. Chuẩn bị dữ liệu và nhãn cho biểu đồ tròn
values = [two_pt_total, three_pt_total, ft_total]
labels = ["2-Point (2P)", "3-Point (3P)", "Free Throws (FT)"]
colors = ["#4C72B0", "#DD8452", "#55A868"]

# 3. Vẽ biểu đồ tròn
# plt.figure(figsize=(8, 8))
# plt.pie(
#     values,
#     labels=labels,
#     autopct="%1.1f%%",
#     colors=colors,
#     startangle=90,
# )
# plt.axis("equal")
# plt.title("Distribution of Points Across the League (2P, 3P, FT)")

# plt.tight_layout()
# plt.show()

#How does a player’s height relate to their total rebounds?
plt.figure(figsize=(11, 6))

scatter = plt.scatter(
    df["height"],
    df["TRB"],
    s=df["total_points"] / 10,
    c=df["field_goal_accuracy"],
    cmap="viridis",
    alpha=0.5,
)

plt.colorbar(scatter, label="Field Goal Accuracy (%)")
plt.grid(True)
plt.title("Player Height vs. Total Rebounds (Sized by Total Points)")
plt.xlabel("Height")
plt.ylabel("Total Rebounds (TRB)")

plt.tight_layout()
plt.show()