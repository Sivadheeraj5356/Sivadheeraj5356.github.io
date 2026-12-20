"""Run with Python and an authenticated gh CLI. Public upstream contributions only."""
import argparse
import datetime
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        href = dict(attrs).get("href")
        if tag == "a" and href:
            self.urls.add(href.rstrip("/").lower())


def missing(html, pulls):
    links = Links()
    links.feed(html)
    return sorted({p["url"] for p in pulls
                   if not p["url"].lower().startswith("https://github.com/sivadheeraj5356/")
                   and p["url"].lower() not in links.urls})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--since", type=datetime.date.fromisoformat,
                        default=datetime.date.today().replace(day=1))
    args = parser.parse_args()
    pulls = json.loads(subprocess.check_output([
        "gh", "search", "prs", "--author", "Sivadheeraj5356", "--merged",
        "--visibility", "public", "--merged-at", ">=" + args.since.isoformat(),
        "--limit", "1000", "--json", "url"]))
    if len(pulls) >= 1000:
        raise SystemExit("Search limit reached. Narrow the date range.")
    todo = missing(Path(__file__).with_name("index.html").read_text(encoding="utf-8"), pulls)
    print(f"{len(todo)} upstream merges missing from Artifacts since {args.since}")
    for url in todo:
        print(url)
    raise SystemExit(int(bool(todo)))
