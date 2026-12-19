#!/usr/bin/env python3
"""Opportunity Scout — a TinyFish agentic app by Wang Jiahao.

Problem: students drown in scholarship / hackathon / internship listings.
Aggregators exaggerate, deadlines hide in long pages, and eligibility
(degree level, language certificates, transcripts) decides everything.

What this app does, using only TinyFish primitives:
  1. TinySearch  — finds candidate opportunity pages on the live web.
  2. TinyFetch   — reads each page as clean markdown.
  3. Local rules — extract deadline mentions and eligibility signals,
     score each opportunity for a given student profile, and emit a
     ranked Markdown report where every claim links to its source page.

No scraping code, no browser automation of our own: TinyFish is the web
layer. Search and Fetch are free for everyone, so a student can run this
daily at zero cost.

Usage:
  export TINYFISH_API_KEY=...        # from https://agent.tinyfish.ai/api-keys
  python3 opportunity_scout.py --query "fully funded undergraduate scholarship 2027"
  python3 opportunity_scout.py --demo          # offline demo, no key needed
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request

SEARCH_URL = "https://api.search.tinyfish.ai"
FETCH_URL = "https://api.fetch.tinyfish.ai"

# Signals that matter to a junior-college student applying abroad.
POSITIVE_SIGNALS = {
    "fully funded": 3, "full scholarship": 3, "tuition waiver": 2,
    "no ielts": 3, "without ielts": 3, "english-taught": 1,
    "junior college": 3, "vocational": 2, "associate degree": 2,
    "travel covered": 2, "stipend": 1, "monthly allowance": 1,
    "open to international": 2, "all nationalities": 2,
}
NEGATIVE_SIGNALS = {
    "phd only": -4, "doctoral": -3, "master's degree required": -3,
    "ielts 7.0": -2, "ielts 7.5": -3, "native english speaker": -3,
    "us citizens only": -4, "eu citizens only": -4,
    "application fee": -1,
}
DEADLINE_RE = re.compile(
    r"(?:deadline|apply by|closes?|due)[^.\n]{0,60}?"
    r"(\d{4}-\d{2}-\d{2}|\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}"
    r"|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4})",
    re.IGNORECASE,
)


def _request(url: str, api_key: str, payload: dict | None = None) -> dict:
    headers = {"X-API-Key": api_key}  # REST auth; Bearer is rejected
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=150) as resp:
        return json.loads(resp.read().decode())


def tiny_search(query: str, api_key: str, purpose: str) -> list[dict]:
    params = urllib.parse.urlencode({"query": query, "purpose": purpose, "page": 0})
    body = _request(f"{SEARCH_URL}?{params}", api_key)
    return body.get("results", [])


def tiny_fetch(urls: list[str], api_key: str) -> dict[str, str]:
    """Return {url: markdown}. TinyFetch can return HTTP 200 with per-URL
    failures in errors[], so both lists must be read."""
    body = _request(FETCH_URL, api_key, {"urls": urls[:10], "format": "markdown"})
    pages = {r["url"]: r.get("text") or "" for r in body.get("results", [])}
    for err in body.get("errors", []):
        print(f"  ! fetch failed: {err.get('url')} ({err.get('error')})", file=sys.stderr)
    return pages


def score_page(text: str) -> tuple[int, list[str]]:
    low = text.lower()
    score, hits = 0, []
    for phrase, weight in {**POSITIVE_SIGNALS, **NEGATIVE_SIGNALS}.items():
        if phrase in low:
            score += weight
            hits.append(f"{phrase} ({weight:+d})")
    return score, hits


def extract_deadlines(text: str) -> list[str]:
    return sorted({m.group(1) for m in DEADLINE_RE.finditer(text)})


def build_report(rows: list[dict]) -> str:
    lines = ["# Opportunity Scout report", "",
             "Every row links to the page TinyFetch read. Verify on the official page before applying.", ""]
    for r in sorted(rows, key=lambda x: -x["score"]):
        lines += [f"## [{r['title']}]({r['url']})",
                  f"- Score: **{r['score']}**  |  Signals: {', '.join(r['signals']) or 'none found'}",
                  f"- Deadline mentions: {', '.join(r['deadlines']) or 'not stated on page'}",
                  f"- Snippet: {r['snippet'][:200]}", ""]
    return "\n".join(lines)


DEMO_PAGES = [
    {"title": "Example Fully Funded Undergraduate Scholarship 2027",
     "url": "https://example.edu/scholarship",
     "snippet": "Fully funded, open to international students.",
     "text": "Fully funded scholarship, tuition waiver plus monthly allowance. "
             "Open to international students, junior college graduates welcome. "
             "No IELTS required for the first round. Deadline: 15 Jan 2027."},
    {"title": "Example Doctoral Fellowship",
     "url": "https://example.edu/phd",
     "snippet": "Doctoral fellowship for researchers.",
     "text": "PhD only. Doctoral candidates with IELTS 7.5. Apply by 2027-03-01."},
]


def run_demo() -> str:
    rows = []
    for p in DEMO_PAGES:
        score, signals = score_page(p["text"])
        rows.append({**p, "score": score, "signals": signals,
                     "deadlines": extract_deadlines(p["text"])})
    return build_report(rows)


def run_live(query: str, limit: int) -> str:
    api_key = os.environ.get("TINYFISH_API_KEY")
    if not api_key:
        sys.exit("Set TINYFISH_API_KEY (create one at https://agent.tinyfish.ai/api-keys) or use --demo.")
    results = tiny_search(query, api_key,
                          purpose="official scholarship, hackathon or internship pages with eligibility and deadlines")
    results = results[:limit]
    pages = tiny_fetch([r["url"] for r in results], api_key)
    rows = []
    for r in results:
        text = pages.get(r["url"], "")
        score, signals = score_page(text or r.get("snippet", ""))
        rows.append({"title": r.get("title", r["url"]), "url": r["url"],
                     "snippet": r.get("snippet", ""), "score": score,
                     "signals": signals, "deadlines": extract_deadlines(text)})
    return build_report(rows)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--query", default="fully funded undergraduate scholarship international students 2027")
    ap.add_argument("--limit", type=int, default=8)
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--out", help="write report to this file instead of stdout")
    args = ap.parse_args()
    report = run_demo() if args.demo else run_live(args.query, args.limit)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"wrote {args.out}")
    else:
        print(report)


if __name__ == "__main__":
    main()
