"""Build data/*.csv from nflverse's games file (archive/games.csv).

- games.csv: every NFL game since the 1999 season (regular season and playoffs), scheduled and played, as nflverse
  publishes it, minus the betting odds columns and other sites' ids.
- seasons.csv: per regular season, games played at a home stadium, home wins, ties, home win share and average
  points per game (neutral-site games left out).

    python3 scripts/build.py
"""
import collections, csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
KEEP = ["game_id", "season", "game_type", "week", "gameday", "weekday", "gametime", "away_team", "away_score",
        "home_team", "home_score", "location", "result", "total", "overtime", "away_rest", "home_rest",
        "spread_line", "total_line", "div_game", "roof", "surface", "temp", "wind", "away_qb_name", "home_qb_name",
        "away_coach", "home_coach", "referee", "stadium_id", "stadium"]


def main():
    src = list(csv.DictReader(open(ROOT / "archive" / "games.csv", encoding="utf-8")))
    games = [{k: r[k] for k in KEEP} for r in src]
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "games.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=KEEP, lineterminator="\n")
        w.writeheader()
        w.writerows(games)
    s = collections.defaultdict(lambda: collections.Counter())
    for r in src:
        if r["game_type"] != "REG" or r["location"] != "Home" or r["home_score"] == "":
            continue
        c = s[int(r["season"])]
        res = int(r["result"])
        c["games"] += 1
        c["home_wins"] += res > 0
        c["away_wins"] += res < 0
        c["ties"] += res == 0
        c["points"] += int(r["total"])
    scheduled = collections.Counter(int(r["season"]) for r in src if r["game_type"] == "REG")
    seasons = [{"season": y, "games": c["games"], "home_wins": c["home_wins"], "away_wins": c["away_wins"], "ties": c["ties"],
                "home_win_pct": round(100 * (c["home_wins"] + c["ties"] / 2) / c["games"], 1),
                "points_per_game": round(c["points"] / c["games"], 1),
                "complete": "true" if c["games"] + sum(1 for r in src if r["season"] == str(y) and r["game_type"] == "REG" and r["location"] == "Neutral") >= scheduled[y] else "false"}
               for y, c in sorted(s.items())]
    with open(ROOT / "data" / "seasons.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(seasons[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(seasons)
    print(len(games), "games;", len(seasons), "seasons")


if __name__ == "__main__":
    main()
