# Fact check: nfl-games

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks in `archive/games.csv` (regular season, location Home, played): home wins plus half ties over games, 1999-2018 pooled 57.4%, 2019-2025 pooled 53.2%, 2020 50.4%; mean total points 1999-2001 41.1, 2020 49.6, 2024 45.8, 2025 46.2; 7,548 rows; 27 rows with game_type SB.

Claims not in the data: the licence (nflverse-data repository licence CC BY 4.0); most 2020 games played without fans; nflverse's sign convention for spread_line (nfldata DATASETS.md).
