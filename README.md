<!-- Yair Friedensohn, 2026-12-22 -->
<!-- project page for the chess dashboard -->

# Chess Performance & Opening Analytics

An interactive one-screen dashboard of 20,058 games from Lichess, built for chess players and coaches who want to decide which openings to prepare.

### [Click here to open the dashboard](https://yair-fr.github.io/Chess-Performance-Opening-Analytics/)

Nothing to install, it opens in the browser. The image below is a link too.

[![The dashboard: three key figures on top, then opening families, how games end, win rate by rating and the six most played openings](images/dashboard.png)](https://yair-fr.github.io/Chess-Performance-Opening-Analytics/)

## What the data says

White wins 49.86% of the games, Black wins 45.40% and the rest are draws. So White has an edge over Black, but wins just under half of all games.

The gaps between openings are much bigger. In the most played one, Van't Kruijs Opening, White wins only 34.24%. In the Mieses-Kotroc line of the Scandinavian Defense it's 63.32%. That doesn't prove the opening is the reason, but it shows a coach where to look first.

I also thought White's edge would grow with skill. It doesn't. White does best between 1200 and 1399 (51.86%) and worst at 1800 and above (48.14%).

## How to use it

Pick a game type, an ending or a rating range at the top, and everything on the screen updates. Click an opening family to see its six most played openings, then click one of them to focus on it. The donut works as a filter too. Hover over a bar to read what the family means, and press Reset to start over.

![Drill-down into the Scotch Game, with all the figures recalculated for it](images/drill-down.png)

*Open Games & French, then Scotch Game: 271 games. The key figures, the donut and the rating chart now show only these games.*

## The data

The games come from the [Lichess Chess Games dataset on Kaggle](https://www.kaggle.com/datasets/datasnaek/chess): 20,058 rows and 16 columns. Three things are worth knowing before you compare numbers.

- 945 rows repeat a game that is already in the file: 429 are exact copies, and in the other 516 only the date and `TRUE`/`True` are written differently. I kept them so the totals match the original file. Without them there are 19,113 games and White's win rate is 49.94%, almost the same. The top of the table does change: the Sicilian Defense (349 games) passes Van't Kruijs Opening (342).
- 950 games have no winner, but only 906 are marked as a draw. The other 44 ran out of time and were scored as draws.
- A game's rating is the average of the two players' ratings.

## Search the checked rows

A script compared the first 300 rows of `games.csv` with what the dashboard read, one by one. All 300 match.

### [Open the live search](https://yair-fr.github.io/Chess-Performance-Opening-Analytics/search.html)

Type a few words and the table filters as you type. Or start from one of these:

[Sicilian](https://yair-fr.github.io/Chess-Performance-Opening-Analytics/search.html?q=sicilian) | [White wins by mate](https://yair-fr.github.io/Chess-Performance-Opening-Analytics/search.html?q=white+mate) | [Expert games](https://yair-fr.github.io/Chess-Performance-Opening-Analytics/search.html?q=expert) | [Timeouts](https://yair-fr.github.io/Chess-Performance-Opening-Analytics/search.html?q=outoftime)

A README can't run a search itself, so it opens on its own page. The full table is in [first_300_rows_check.csv](first_300_rows_check.csv).

## Run it yourself

The easiest way is the [live page](https://yair-fr.github.io/Chess-Performance-Opening-Analytics/). You can also download `index.html` and open it in a browser. The data is inside the file, so there's nothing to install.

To check the main numbers against the source, keep `index.html`, `games.csv` and `verify.py` in one folder and run:

```
pip install pandas
python verify.py
```

## Files

| File | What it is |
|---|---|
| `index.html` | The dashboard, plain HTML, CSS and JavaScript ([view it live](https://yair-fr.github.io/Chess-Performance-Opening-Analytics/)) |
| `games.csv` | The original data |
| `verify.py` | Recalculates the main numbers from the CSV |
| `first_300_rows_check.csv` | The first 300 rows, CSV value next to dashboard value |
| `search.html` | Live search over those 300 rows |
| `prompts.md` | The main prompts I gave Claude |
| `layout_sketch.png` | The planned layout |
| `images/` | Screenshots for this page |

I made this for the Business Intelligence course at Bar-Ilan University. Claude wrote the code. I set the requirements and the design rules, and chose what stayed on the screen.
