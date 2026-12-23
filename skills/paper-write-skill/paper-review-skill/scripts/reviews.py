"""Search public candidates or fetch discussion bundles. Python 3.10+."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlencode
from urllib.request import urlopen

HF = "https://datasets-server.huggingface.co/"
DATASET = "Jasonpicky/openreview_raw"
API = "https://api2.openreview.net/notes"
ERRORS = (OSError, ValueError, KeyError, TypeError)


def request(url, **params):
    with urlopen(url + "?" + urlencode(params), timeout=45) as response:
        return json.load(response)


def pages(endpoint, **params):
    offset = 0
    while True:
        if endpoint == "api":
            data = request(API, offset=offset, limit=100, **params)
            rows, total = data["notes"], data["count"]
        else:
            paging = {"offset": offset} if offset else {}
            data = request(HF + endpoint, dataset=DATASET, config="default",
                           split="train", **params, length=100, **paging)
            if data.get("partial") or any(r.get("truncated_cells") for r in data["rows"]):
                raise ValueError("Partial or truncated HF response")
            rows, total = [r["row"] for r in data["rows"]], data["num_rows_total"]
        if not rows and offset < total:
            raise ValueError("Pagination ended early")
        yield from rows
        offset += len(rows)
        if offset >= total:
            return


def candidates(query, limit, budget):
    seen = set()
    for count, row in enumerate(pages("search", query=query), 1):
        if row["forum_id"] not in seen:
            seen.add(row["forum_id"])
            yield {k: row.get(k) for k in ("forum_id", "forum_title", "venue", "year", "forum_url")}
        if len(seen) >= limit or count >= budget:
            return


def unwrap(value):
    return value.get("value") if isinstance(value, dict) and "value" in value else value


def normalize(row, api):
    if api:
        invitation = row["invitations"][0].split("/")[-1]
        return dict(id=row["id"], parent=row.get("replyto"), type=invitation.lower(),
                    created=row.get("cdate"), signatures=row.get("signatures", []),
                    text="\n".join(f"{k}: {unwrap(v)}" for k, v in row["content"].items()))
    return dict(id=row["note_id"], parent=row["note_replyto"], type=row["note_type"],
                created=row["note_created"], signatures=row.get("note_signatures", []),
                text=row["note_text"])


def discussion(forum, source):
    api = source == "api"
    rows = pages("api", forum=forum) if api else pages("filter", where=f'"forum_id"=\'{forum}\'')
    notes, children, title = {}, defaultdict(list), None
    for row in rows:
        if row["forum" if api else "forum_id"] != forum:
            raise ValueError("Unexpected forum")
        if api and row["id"] == forum:
            title = unwrap(row["content"].get("title"))
            continue
        if not api:
            title = row["forum_title"]
        note = normalize(row, api)
        if note["id"] in notes:
            raise ValueError("Duplicate note, check pagination")
        notes[note["id"]] = note
    if not notes:
        raise ValueError("No public replies")
    roots, detached = [], []
    for key in sorted(notes, key=lambda k: (int(notes[k]["created"] or 0), k)):
        parent = notes[key]["parent"]
        if parent == forum:
            roots.append(key)
        elif parent in notes:
            children[parent].append(key)
        else:
            detached.append(key)
    for key in notes:
        path = set()
        while key in notes:
            if key in path:
                raise ValueError("Cycle in replies")
            path.add(key)
            key = notes[key]["parent"]
    return dict(forum_id=forum, title=title, url="https://openreview.net/forum?id=" + forum,
                source=API if api else DATASET, fetched=datetime.now(timezone.utc).isoformat(),
                counts=dict(Counter(n["type"] for n in notes.values())),
                roots=roots, detached=detached, children=children, notes=notes)


def fetch(forum, source):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", forum):
        raise ValueError("Invalid forum ID")
    if source != "auto":
        return discussion(forum, source)
    try:
        return discussion(forum, "hf")
    except ERRORS as error:
        print(f"{forum} HF: {error}, trying API v2", file=sys.stderr)
        return discussion(forum, "api")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    search = commands.add_parser("search")
    search.add_argument("query")
    search.add_argument("--limit", type=int, default=30)
    search.add_argument("--max-rows", type=int, default=1000)
    get = commands.add_parser("fetch")
    get.add_argument("forums", nargs="+")
    get.add_argument("--source", choices=["auto", "hf", "api"], default="auto")
    get.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.command == "search":
        try:
            for row in candidates(args.query, args.limit, args.max_rows):
                print(json.dumps(row))
        except ERRORS as error:
            parser.error(str(error))
        return 0
    args.out.mkdir(parents=True, exist_ok=True)
    failed = False
    for forum in dict.fromkeys(args.forums):
        try:
            bundle = fetch(forum, args.source)
            with (args.out / f"{forum}.json").open("x", encoding="utf-8") as stream:
                json.dump(bundle, stream, ensure_ascii=False, indent=2)
            print(f"{forum}: {bundle['counts']}, detached={len(bundle['detached'])}")
        except ERRORS as error:
            failed = True
            print(f"{forum!a}: {error}", file=sys.stderr)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
