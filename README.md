NFL home teams won 57% of regular-season games from 1999 to 2018, but only about 53% since 2019, and half in 2020, when stadiums were empty or nearly empty. This dataset has every NFL game since the 1999 season, regular season and playoffs up to the Super Bowl, with the score, closing point spread and over/under, stadium, roof, surface, weather, starting quarterbacks, coaches and referee, from nflverse, and a table of home win share and scoring by season.

## What stands out

- **Home advantage has shrunk.** Home teams won 57.4% of regular-season games in 1999-2018 and 53.2% in 2019-2025. In 2020, with empty or nearly empty stadiums, they won 50.4%, almost a coin toss.
- **More points.** Games averaged 41 points in 1999-2001 and about 46 in 2024-2025; the highest was 49.6 in 2020.
- **7,485 games played** from week 1 of 1999 to mid-December 2026, including 27 Super Bowls, plus the rest of the 2026 schedule.

## Data

- `data/games.csv`: one row per game since the 1999 season, played or scheduled (unplayed games have no score), with game type, week, date, teams, scores, overtime, rest days, closing spread and total, division game, roof, surface, temperature, wind, starting quarterbacks, head coaches, referee and stadium.
- `data/seasons.csv`: one row per regular season with games played at a home stadium, home and away wins, ties, the home win share and average points per game.

## Caveats

- **Team codes are those of the season.** When a team moved, its code changed: the Rams are STL to 2015 and LA from 2016, the Chargers SD to 2016 and LAC from 2017, the Raiders OAK to 2019 and LV from 2020. Map the old codes to follow a franchise across seasons. Houston (HOU) joined in 2002.
- **Neutral-site games are left out of the home share** (Super Bowls, international games, and games moved to another stadium, such as three 49ers games played in Arizona in 2020).
- **Some international games show the home team's own stadium.** For a few 2025 games played abroad (for example in São Paulo and Dublin) the `stadium` field names the home team's usual stadium; `location` is still Neutral.
- **Stadium names can be out of date.** nflverse is slow to pick up new names: Washington's stadium is still FedExField in the 2024 and 2025 rows, though it was renamed Northwest Stadium in 2024.
- **Betting lines are closing lines** as nflverse records them; the spread is from the home team's side.
- **The current season is incomplete** and flagged in `seasons.csv`.

## Source and licence

nflverse, [nflverse-data](https://github.com/nflverse/nflverse-data) release "schedules", `games.csv` (compiled by Lee Sharpe in nflverse/nfldata), retrieved 19 December 2026; the file is archived in `archive/`.

CC BY 4.0, the licence of the nflverse-data repository. Game results and schedules are facts. Credit: "Data: nflverse (nflverse-data, games), CC BY 4.0."

Changes made here: the betting odds columns (moneylines and spread and total odds), other sites' game ids and the quarterback ids dropped; season summaries computed.

## Upkeep

Living, updated monthly. nflverse updates the file during the season; a GitHub Action (`.github/workflows/update.yml`) runs on the 1st of each month, re-downloads it, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the chart are updated.
