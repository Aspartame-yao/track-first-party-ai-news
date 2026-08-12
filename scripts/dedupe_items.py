#!/usr/bin/env python3
import json, sys
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

DROP = {"utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "ref", "source"}

def canonical_url(url: str) -> str:
    p = urlsplit(url.strip())
    query = urlencode(sorted((k, v) for k, v in parse_qsl(p.query) if k.lower() not in DROP))
    path = p.path.rstrip("/") or "/"
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), path, query, ""))

def dedupe(items: list[dict]) -> list[dict]:
    seen, output = set(), []
    for item in items:
        source = item.get("primary_source", {})
        url = canonical_url(source.get("url", ""))
        key = url or (item.get("title", "").strip().casefold(), item.get("published_at", "")[:10])
        if key in seen:
            continue
        seen.add(key)
        if url:
            source["url"] = url
            item["primary_source"] = source
        output.append(item)
    return output

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: dedupe_items.py ITEMS.json")
    data = json.loads(Path(sys.argv[1]).read_text())
    print(json.dumps(dedupe(data), ensure_ascii=False, indent=2))
