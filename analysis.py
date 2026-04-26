print("Script is running...\n")

import pandas as pd

df = pd.read_csv("results.csv")

# Preview data
print("=== DATA PREVIEW ===")
print(df.head())

# 1. Total matches
print("\n=== TOTAL MATCHES ===")
print("Total matches:", df.shape[0])

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# 2. Date range
print("\n=== DATE RANGE ===")
print("Earliest match:", df["date"].min())
print("Latest match:", df["date"].max())

# 3. Unique countries
countries = pd.concat([df["home_team"], df["away_team"]]).unique()
print("\n=== UNIQUE COUNTRIES ===")
print("Number of unique countries:", len(countries))

# 4. Most frequent home team
print("\n=== MOST FREQUENT HOME TEAM ===")
print(df["home_team"].value_counts().head(1))
df["total_goals"] = df["home_score"] + df["away_score"]
print("\n=== AVERAGE GOALS PER MATCH ===")
print(df["total_goals"].mean())
print("\n=== HIGHEST SCORING MATCH ===")
print(df.loc[df["total_goals"].idxmax()])
print("\n=== HOME VS AWAY GOALS ===")

home_goals = df["home_score"].sum()
away_goals = df["away_score"].sum()

print("Home goals:", home_goals)
print("Away goals:", away_goals)
print("\n=== MOST COMMON TOTAL GOALS ===")
print(df["total_goals"].mode()[0])
print("\nAnalysis complete.")