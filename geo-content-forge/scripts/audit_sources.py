#!/usr/bin/env python3
"""Audit the reachability of source URLs cited in a GEO content draft.

Extracts URLs from a markdown file (or --urls), checks each over HTTP, and
classifies it. Restricted responses (401/403/429/451) are NOT treated as
failures (the source exists, it just blocks bots — we must NOT bypass auth).
Genuine failures (DNS error, timeout, 404, 5xx) exit with code 2 so this can
gate a pipeline. Stdlib only.

Usage:
  audit_sources.py <draft.md>
  audit_sources.py --urls https://a.com https://b.com
  audit_sources.py <draft.md> --json sources_audit.json --timeout 8
"""
import argparse
import json
import re
import sys
import urllib.request
import urllib.error
from urllib.parse import urlparse

URL_RE = re.compile(r"https?://[^\s)\]\"'>}）】]+")
UA = "geo-content-forge/1.0 (+source-reachability-audit; respects robots, no auth bypass)"
RESTRICTED = {401, 403, 429, 451}


def extract_urls(text):
    seen, out = set(), []
    for m in URL_RE.findall(text):
        u = m.rstrip(".,;:'\"")
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def classify(url):
    host = (urlparse(url).hostname or "").lower()
    if any(host.endswith(s) for s in (".gov", ".edu", ".gov.cn", ".edu.cn")):
        return "authority"
    if re.search(r"(arxiv|schema|w3|iso|nist|who|oecd)\.", host):
        return "method_or_standard"
    return "third_party"


def check(url, timeout):
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            code = resp.getcode()
            return ("ok" if code and code < 400 else "failed"), code
    except urllib.error.HTTPError as e:
        return ("restricted" if e.code in RESTRICTED else "failed"), e.code
    except Exception as e:  # DNS / timeout / connection / TLS
        return "failed", f"{type(e).__name__}: {e}"


def main():
    ap = argparse.ArgumentParser(description="Audit source URL reachability for a GEO draft.")
    ap.add_argument("file", nargs="?", help="markdown/text file to scan for URLs")
    ap.add_argument("--urls", nargs="*", default=[], help="explicit URLs to check")
    ap.add_argument("--timeout", type=float, default=8.0)
    ap.add_argument("--json", help="write the audit result to this JSON path")
    args = ap.parse_args()

    urls = list(args.urls)
    if args.file:
        try:
            urls += extract_urls(open(args.file, encoding="utf-8").read())
        except OSError as e:
            print(f"cannot read {args.file}: {e}", file=sys.stderr)
            return 2
    # dedupe preserving order
    urls = list(dict.fromkeys(urls))

    if not urls:
        print("No URLs found. (A draft with zero cited sources is itself a quality-gate warning.)")
        if args.json:
            json.dump({"results": [], "summary": {"total": 0, "failed": 0}}, open(args.json, "w"))
        return 0

    results, failed = [], 0
    for u in urls:
        status, detail = check(u, args.timeout)
        if status == "failed":
            failed += 1
        row = {"url": u, "type": classify(u), "status": status, "detail": detail}
        results.append(row)
        print(f"[{status:10}] {classify(u):18} {u}  ({detail})")

    summary = {"total": len(urls), "ok": sum(r["status"] == "ok" for r in results),
               "restricted": sum(r["status"] == "restricted" for r in results), "failed": failed}
    print(f"\nSummary: {summary}")
    if args.json:
        json.dump({"results": results, "summary": summary}, open(args.json, "w"),
                  ensure_ascii=False, indent=2)
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
