"""Download nflverse's games (schedules and results) file from the nflverse-data "schedules" release into archive/.

    python3 scripts/fetch.py
"""
import pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = "https://github.com/nflverse/nflverse-data/releases/download/schedules/games.csv"


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "datahub.io data bot"})
    with urllib.request.urlopen(req, timeout=120) as r:
        body = r.read()
    if not body.startswith(b"game_id,season,game_type,week,gameday") or body.count(b"\n") < 7000:
        raise SystemExit("unexpected response")
    (ROOT / "archive" / "games.csv").write_bytes(body)
    print("fetched", body.count(b"\n"), "lines")


if __name__ == "__main__":
    main()
