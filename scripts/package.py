"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
GAMES = [
    F("game_id", "string", "nflverse game id: season, week, away team, home team."),
    F("season", "integer", "Season (a season's playoffs and Super Bowl fall in the following January and February)."),
    F("game_type", "string", "REG regular season, WC wild card, DIV divisional, CON conference championship, SB Super Bowl.", constraints={"enum": ["REG", "WC", "DIV", "CON", "SB"]}),
    F("week", "integer", "Week of the season (playoff weeks follow the regular season)."),
    F("gameday", "date", "Date of the game."), F("weekday", "string", "Day of the week."),
    F("gametime", "string", "Kick-off time, US Eastern (HH:MM), where known."),
    F("away_team", "string", "Away team abbreviation as of that season (for example OAK for the Raiders to 2019 and LV from 2020; SD to 2016 then LAC; STL to 2015 then LA)."),
    F("away_score", "integer", "Away team's points; blank for games not yet played."),
    F("home_team", "string", "Home team abbreviation as of that season (see away_team)."), F("home_score", "integer", "Home team's points."),
    F("location", "string", "Home, or Neutral for games at a neutral site (Super Bowls, international games, and games moved to another stadium)."),
    F("result", "integer", "Home score minus away score."), F("total", "integer", "Home plus away score."),
    F("overtime", "integer", "1 if the game went to overtime."),
    F("away_rest", "integer", "Days since the away team's previous game."), F("home_rest", "integer", "Days since the home team's previous game."),
    F("spread_line", "number", "Closing point spread, from the home team's side (positive means the home team was favoured), as nflverse gives it."),
    F("total_line", "number", "Closing over/under line for total points."),
    F("div_game", "integer", "1 for games between division rivals."),
    F("roof", "string", "outdoors, dome, closed or open."), F("surface", "string", "Playing surface (grass or a turf brand)."),
    F("temp", "integer", "Temperature, °F, for outdoor games where known."), F("wind", "integer", "Wind speed, mph, for outdoor games where known."),
    F("away_qb_name", "string", "Away team's starting quarterback."), F("home_qb_name", "string", "Home team's starting quarterback."),
    F("away_coach", "string", "Away team's head coach."), F("home_coach", "string", "Home team's head coach."),
    F("referee", "string", "Referee."), F("stadium_id", "string", "nflverse stadium id."), F("stadium", "string", "Stadium name as nflverse gives it, which can lag a renaming by a season or more (a few 2025 international games show the home team's usual stadium)."),
]
pkg = {
    "name": "nfl-games",
    "title": "NFL Game Results since 1999",
    "description": "NFL home teams won 57% of regular-season games from 1999 to 2018 but only about 53% since 2019, and half in 2020, when stadiums were empty or nearly empty. Every NFL game since the 1999 season, regular season and playoffs to the Super Bowl, with scores, closing betting lines, stadium, roof, weather, starting quarterbacks and coaches, from nflverse. Updated monthly.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "NFL game results CSV", "NFL scores since 1999", "NFL home field advantage", "Super Bowl results", "NFL schedule data",
        "NFL point spread closing line", "NFL weather games", "NFL starting quarterbacks by game", "nflverse games", "NFL points per game by season",
        "NFL playoffs results", "NFL 2026 season",
    ],
    "licenses": [{"name": "CC-BY-4.0", "title": "Creative Commons Attribution 4.0 (nflverse-data repository); credit nflverse. Game results are facts.",
                  "path": "https://github.com/nflverse/nflverse-data"}],
    "sources": [
        {"title": "nflverse, nflverse-data release 'schedules': games.csv (compiled by Lee Sharpe, nfldata)", "path": "https://github.com/nflverse/nflverse-data/releases/tag/schedules"},
        {"title": "nflverse nfldata, games data documentation", "path": "https://github.com/nflverse/nfldata/blob/master/DATASETS.md"},
    ],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 220,
               "gate": {"resources": {"games": {"key": "game_id", "minRows": 7400, "maxKeyLoss": 0.01}}}},
    "resources": [
        {"path": "data/games.csv", "name": "games", "title": "Every NFL game since the 1999 season", "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": GAMES, "primaryKey": ["game_id"]}},
        {"path": "data/seasons.csv", "name": "seasons", "title": "Home win share and points per game by regular season", "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("season", "integer", "Season."), F("games", "integer", "Regular-season games played at a home stadium (neutral-site games left out)."),
             F("home_wins", "integer", "Games the home team won."), F("away_wins", "integer", "Games the away team won."), F("ties", "integer", "Tied games."),
             F("home_win_pct", "number", "Home wins plus half the ties, as a percent of games, 1 decimal."),
             F("points_per_game", "number", "Average total points per game, 1 decimal."),
             F("complete", "boolean", "False for a season still being played."),
         ], "primaryKey": ["season"]}},
    ],
    "views": [{
        "name": "home-win-share",
        "title": "NFL home teams win less often: 57% of games in 1999-2018, about 53% since 2019",
        "description": "Share of regular-season games won by the home team each season, 1999 to 2025, counting ties as half (neutral-site games left out). It fell to 50% in 2020, when stadiums were empty or nearly empty.",
        "resourceName": "seasons",
        "specType": "plot",
        "spec": {
            "height": 320, "marginLeft": 45,
            "x": {"tickFormat": "d", "label": "Season"},
            "y": {"grid": True, "label": "Home teams' win share (%)", "domain": [45, 65]},
            "marks": [
                {"type": "ruleY", "staticData": [{"y": 50}], "y": "y", "stroke": "#9ca3af", "strokeDasharray": "4,3"},
                {"type": "line", "x": "season", "y": "home_win_pct", "stroke": "#111827", "filter": [{"field": "complete", "eq": True}]},
                {"type": "dot", "x": "season", "y": "home_win_pct", "fill": "#111827", "r": 2.5, "filter": [{"field": "complete", "eq": True}]},
            ],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
