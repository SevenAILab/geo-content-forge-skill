#!/usr/bin/env python3
"""为 GEO 内容草稿生成可机器检查的质量报告。

脚本会按 references/quality-gates.md 中的硬门槛和软提醒检查 Markdown
文章，并输出 quality-report.json。任一硬门槛失败时返回 2，报告中的
next_action 会变成 "需修复"。只使用 Python 标准库。

Usage:
  quality_check.py <article.md> [--brand 天娃] [--brand-limit 8]
                   [--lang cn|en] [--engine chatgpt] [--data-mode M0]
                   [--sources-json sources.json] [--json quality-report.json]
"""
import argparse
import json
import re
import sys
from pathlib import Path

BANNED_OPENERS = ["在当今", "随着", "众所周知", "在这个", "本文将", "毋庸置疑",
                  "显而易见", "值得注意的是", "在…的时代"]
BANNED_FILLER = ["赋能", "抓手", "闭环", "深耕", "护航", "保驾护航", "全方位",
                 "一站式", "续写华章", "铸就"]
SUPERLATIVES = ["最好", "最佳", "排名第一", "行业第一", "全球第一", "第一品牌", "唯一选择",
                "领先", "顶级", "革命性", "颠覆性", "遥遥领先", "world-class"]
STAT_RE = re.compile(
    r"(\d+(?:\.\d+)?\s*%)|(\$\s?\d[\d,\.]*)|(\d[\d,\.]*\s*(?:万|亿|千|百|个|名|年|天|"
    r"小时|分钟|秒|国|家|条|篇|倍|位|次|人|kWh|GB|MB|ms|x|×|\+))|(\d{4}\s*年)|(\d[\d,\.]*\+)")
QUOTE_RE = re.compile(r"[“\"][^”\"]{6,}[”\"]|「[^」]{6,}」")
URL_RE = re.compile(r"https?://[^\s)\]\"'>}）】]+")


def read_sources(path):
    if path is None:
        return False, [], "未找到 sources.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except OSError as e:
        return False, [], f"无法读取 sources.json：{e}"
    except json.JSONDecodeError as e:
        return False, [], f"sources.json 不是合法 JSON：{e}"

    if isinstance(data, list):
        rows = data
    elif isinstance(data, dict):
        rows = data.get("sources") or data.get("results") or []
    else:
        rows = []

    if not isinstance(rows, list):
        return False, [], "sources.json 中的 sources/results 不是数组"

    return True, [r for r in rows if isinstance(r, dict)], "ok"


def find_sources_json(article_path, explicit):
    if explicit:
        return Path(explicit)

    local = article_path.parent / "sources.json"
    if local.exists():
        return local

    cwd = Path("sources.json")
    if cwd.exists():
        return cwd

    return None


def strip_frontmatter(t):
    if t.startswith("---"):
        end = t.find("\n---", 3)
        if end != -1:
            return t[t.find("\n", end + 1) + 1:]
    return t


def nonspace_len(s):
    return len(re.sub(r"\s", "", s))


def word_count(s):
    return len(re.findall(r"[A-Za-z0-9]+", s))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--brand", default="")
    ap.add_argument("--brand-limit", type=int, default=0)
    ap.add_argument("--lang", choices=["cn", "en"], default="cn")
    ap.add_argument("--engine", default="unspecified")
    ap.add_argument("--data-mode", default="M0")
    ap.add_argument("--sources-json", default=None)
    ap.add_argument("--json", default=None)
    args = ap.parse_args()

    article_path = Path(args.file)
    try:
        raw = article_path.read_text(encoding="utf-8")
    except OSError as e:
        print(f"无法读取文章文件 {args.file}: {e}", file=sys.stderr)
        return 2
    text = strip_frontmatter(raw)
    lines = text.splitlines()

    sources_path = find_sources_json(article_path, args.sources_json)
    sources_valid, source_rows, sources_error = read_sources(sources_path)
    ledger_urls = [
        str(row.get("url")).strip()
        for row in source_rows
        if row.get("url") and str(row.get("url")).strip()
    ]

    h1 = [l for l in lines if re.match(r"^#\s+\S", l)]
    h2 = [l for l in lines if re.match(r"^##\s+\S", l)]
    h3 = [l for l in lines if re.match(r"^###\s+\S", l)]

    # context-free summary = first non-heading, non-blank, non-list paragraph
    summary = ""
    after_h1 = False
    for l in lines:
        if re.match(r"^#\s", l):
            after_h1 = True
            continue
        s = l.strip()
        if after_h1 and s and not s.startswith("#") and not s.startswith(("-", "*", "|", ">")):
            summary = s
            break
    summary_metric = nonspace_len(summary) if args.lang == "cn" else word_count(summary)

    body_metric = nonspace_len(text) if args.lang == "cn" else word_count(text)
    stats = STAT_RE.findall(text)
    stats_n = len(stats)
    quotes_n = len(QUOTE_RE.findall(text)) + sum(1 for l in lines if l.strip().startswith(">"))
    urls = URL_RE.findall(text)
    all_urls = list(dict.fromkeys([*urls, *ledger_urls]))

    # FAQ count: ### under an H2 whose title looks like FAQ
    faq_n = 0
    in_faq = False
    for l in lines:
        if re.match(r"^##\s", l):
            in_faq = bool(re.search(r"(FAQ|常见问题|Frequently|问答)", l, re.I))
        elif in_faq and re.match(r"^###\s", l):
            faq_n += 1

    answer_blocks = sum(1 for l in h2 if not re.search(
        r"(FAQ|常见问题|来源|参考|Sources|References|术语)", l, re.I))

    body_lower = text
    banned_open = sum(1 for p in BANNED_OPENERS if any(
        ln.strip().startswith(p) for ln in lines))
    banned_fill = sum(body_lower.count(w) for w in BANNED_FILLER)
    superl = sum(body_lower.count(w) for w in SUPERLATIVES)
    brand_n = body_lower.count(args.brand) if args.brand else 0
    has_date = bool(re.search(r"(最后更新|更新[:：]|Last updated|20\d{2}[-/.年]\d{1,2})", text))
    has_table = "|" in text and re.search(r"\|.*\|.*\|", text) is not None

    smin, smax = (80, 120) if args.lang == "cn" else (40, 60)
    bmin = 1400 if args.lang == "cn" else 700

    HARD = [
        ("context_free_summary_len", smin <= summary_metric <= smax, summary_metric, f"{smin}-{smax}"),
        ("body_length_min", body_metric >= bmin, body_metric, f">={bmin}"),
        ("single_h1", len(h1) == 1, len(h1), "==1"),
        ("h2_present", len(h2) >= 1, len(h2), ">=1"),
        ("self_contained_answer_blocks_min", answer_blocks >= 1, answer_blocks, ">=1"),
        ("direct_quotation_present", quotes_n >= 1, quotes_n, ">=1"),
        ("statistics_count_min_3", stats_n >= 3, stats_n, ">=3"),
        ("faq_count_min_3", faq_n >= 3, faq_n, ">=3"),
        ("sources_json_present_and_valid", sources_valid, sources_error, "valid JSON"),
        ("sources_present", len(all_urls) >= 1, len(all_urls), ">=1"),
        ("banned_openers_zero", banned_open == 0, banned_open, "==0"),
        ("banned_filler_zero", banned_fill == 0, banned_fill, "==0"),
    ]
    if args.brand and args.brand_limit:
        HARD.append(("brand_mentions_within_limit", brand_n <= args.brand_limit,
                     f"{brand_n}/{args.brand_limit}", "<=limit"))

    SOFT = [
        ("sources_count_min_8", len(all_urls) >= 8, len(all_urls), ">=8"),
        ("last_updated_present", has_date, has_date, "True"),
        ("comparison_table_present", has_table, has_table, "present"),
        ("superlatives_count", superl == 0, superl, "==0 (verify each has A-source)"),
    ]

    checks = [{"name": n, "passed": bool(p), "value": v, "expect": e, "level": "hard"}
              for (n, p, v, e) in HARD]
    checks += [{"name": n, "passed": bool(p), "value": v, "expect": e, "level": "soft"}
               for (n, p, v, e) in SOFT]

    hard_fail = [c for c in checks if c["level"] == "hard" and not c["passed"]]
    report = {
        "skill": "geo-content-forge",
        "file": args.file,
        "target_engine": args.engine,
        "data_mode": args.data_mode,
        "sources_json": str(sources_path) if sources_path else None,
        "checks": checks,
        "open_questions": [c["name"] for c in hard_fail],
        "next_action": "需修复" if hard_fail else "可交付",
    }

    out = args.json or "quality-report.json"
    json.dump(report, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    for c in checks:
        mark = "PASS" if c["passed"] else ("FAIL" if c["level"] == "hard" else "warn")
        print(f"[{mark:4}] {c['name']:34} = {c['value']}  (expect {c['expect']})")
    print(f"\n-> {report['next_action']}   (report written to {out})")
    if hard_fail:
        print("   blockers:", ", ".join(report["open_questions"]))
    return 2 if hard_fail else 0


if __name__ == "__main__":
    sys.exit(main())
