# Yair Friedensohn, 2026-12-22
# recomputes the dashboard's baseline numbers from games.csv and checks the rows embedded in index.html
# run from the folder that holds both files: python verify.py
import csv
import io
import re
import sys

import pandas as pd

html = open("index.html", encoding="utf-8").read()
embedded = list(csv.DictReader(io.StringIO(re.search(r'id="csv">\n(.*?)</script>', html, re.S).group(1))))
with open("games.csv", encoding="utf-8-sig", newline="") as f:
    source = [{c: row[c] for c in embedded[0]} for row in csv.DictReader(f)]
same = embedded == source
print("embedded rows identical to games.csv:", same)

games = pd.read_csv("games.csv")
gap = games.white_rating - games.black_rating
tier = pd.cut((games.white_rating + games.black_rating) / 2, [0, 1200, 1400, 1600, 1800, 9999], right=False,
              labels=["<1200", "1200-1399", "1400-1599", "1600-1799", "1800+"])

print("rows:", len(games))
# some copies differ only in how the date and TRUE are written, so count ids too
print("repeated games:", games.id.duplicated().sum(), "| of them exact copies:", games.duplicated().sum())
print("rated %:", round(100 * games.rated.astype(str).str.upper().eq("TRUE").mean(), 2))
print("winner %:", (100 * games.winner.value_counts(normalize=True)).round(2).to_dict())
print("turns mean / median:", round(games.turns.mean(), 2), games.turns.median())
print("avg rating gap:", round(gap.abs().mean(), 2))
print("victory status:", games.victory_status.value_counts().to_dict())
print("families:", games.opening_eco.str[0].value_counts().to_dict())
print("win % by rating tier (avg of both players):")
print((100 * pd.crosstab(tier, games.winner, normalize="index")).round(2).assign(games=tier.value_counts()))
top = games.assign(white=games.winner.eq("white") * 100).groupby("opening_name").agg(
    games=("id", "size"), white_win=("white", "mean"), turns=("turns", "mean"))
print(top.sort_values("games", ascending=False).head(6).round(2))

# the dashboard footer says the leader changes when each game counts once
print("most played, each game counted once:", games.drop_duplicates("id").opening_name.value_counts().head(2).to_dict())

if not same:
    sys.exit("index.html does not match games.csv")
