#!/usr/bin/env python3
"""Score AI visibility runs and print a markdown report.

Input is a JSON Lines file with one record per run. Required fields:
  prompt_id, branded (bool), engine, surface (app|api|agent), country,
  mentioned_brands (list, in order of appearance), recommended_brands (list),
  cited_urls (list)
Optional fields:
  position (int, the tracked brand's place in recommended_brands, null if absent),
  list_size (int), claims (list of {"field","text","correct"}), run_date,
  run_index, cohort (category|buyer), searched (bool),
  collection_error (bool, keeps the record but excludes it from every rate)

Usage:
  python score_runs.py runs.jsonl --brand "Ledgerly=ledgerly.example" \
      --competitor "FreeAgent=freeagent.com" --competitor "Xero=xero.com"
  python score_runs.py runs.jsonl --prompts prompts.csv --brand ... --by cohort
  python score_runs.py new.jsonl --baseline old.jsonl --prompts prompts.csv --brand ...
  python score_runs.py runs.jsonl --brand ... --by country

Counting rules, printed in the report so readers can check them:
  - Only non-branded runs feed share of voice. Branded runs feed the accuracy section.
  - A brand counts once per answer, however often the answer repeats it.
  - A recommended brand also counts as mentioned.
  - Citation share of voice counts answers that cite a page on a tracked brand's own
    domain. Its denominator covers tracked brands only, because untracked brands
    have no known domain.
  - An answer that recommends nobody adds nothing to the recommendation denominator.
  - Cohort and type come from --prompts, matched on prompt_id. Without the file,
    runs keep their own cohort field or fall back to "untagged".
"""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from urllib.parse import urlparse

REQUIRED = ["prompt_id", "branded", "engine", "surface", "country",
            "mentioned_brands", "recommended_brands", "cited_urls"]
LIST_FIELDS = ["mentioned_brands", "recommended_brands", "cited_urls"]


def norm(s):
    return " ".join(str(s).split()).lower()


def host_of(url):
    try:
        h = urlparse(url if "//" in url else "//" + url).hostname or ""
    except ValueError:
        return ""
    h = h.lower()
    return h[4:] if h.startswith("www.") else h


def parse_brand(text):
    name, _, domain = text.partition("=")
    name = name.strip()
    domain = host_of(domain.strip()) if domain.strip() else ""
    if not name:
        sys.exit(f"Bad brand argument: {text!r}. Use Name=domain.example")
    return name, domain


def load(path):
    runs, problems, failures = [], [], []
    with open(path, encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError as e:
                problems.append(f"{path} line {i}: invalid JSON ({e.msg})")
                continue
            missing = [k for k in REQUIRED if k not in rec]
            if missing:
                problems.append(f"{path} line {i}: missing {', '.join(missing)}")
                continue
            bad = [k for k in LIST_FIELDS if not isinstance(rec[k], list)]
            if bad:
                problems.append(f"{path} line {i}: {', '.join(bad)} must be a list")
                continue
            if rec.get("collection_error"):
                failures.append(f"{rec.get('engine', '?')}/{rec['prompt_id']}: "
                                f"{rec.get('error') or rec.get('collection_error')}")
                continue
            runs.append(rec)
    return runs, problems, failures


def load_prompts(path):
    """prompt_id -> {cohort, type} from prompts.csv. Missing columns stay empty."""
    tags = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            row = { (k or "").strip().lower(): (v or "").strip() for k, v in row.items() }
            pid = row.get("id") or row.get("prompt_id")
            if not pid:
                continue
            cohort = row.get("cohort") or row.get("words")
            if not cohort:
                branded = row.get("branded", "").lower()
                cohort = "branded" if branded in ("yes", "true", "1") else "category"
            tags[str(pid)] = {"cohort": cohort.lower(), "type": row.get("type", "").lower()}
    return tags


def apply_tags(runs, tags):
    for r in runs:
        tag = tags.get(str(r["prompt_id"]), {})
        r["_cohort"] = tag.get("cohort") or r.get("cohort") or "untagged"
        r["_type"] = tag.get("type") or r.get("type") or "untagged"


def cited_brands(urls, tracked):
    hits = set()
    for url in urls:
        h = host_of(url)
        for key, (_, domain) in tracked.items():
            if domain and (h == domain or h.endswith("." + domain)):
                hits.add(key)
    return hits


def pct(a, b):
    return None if not b else a / b


def show(value, a, b):
    return "n/a" if value is None else f"{value * 100:.1f}% ({a}/{b})"


def metrics(runs, tracked, me):
    disc = [r for r in runs if not r["branded"]]
    display = {k: v[0] for k, v in tracked.items()}
    mention, rec, cite = Counter(), Counter(), Counter()
    empty_answers = 0
    prompt_has_rec = defaultdict(bool)
    positions = []
    searched = defaultdict(lambda: [0, 0])
    for r in disc:
        recs = {norm(b) for b in r["recommended_brands"]}
        ments = {norm(b) for b in r["mentioned_brands"]} | recs
        for b in r["mentioned_brands"] + r["recommended_brands"]:
            display.setdefault(norm(b), str(b).strip())
        mention.update(ments)
        rec.update(recs)
        cite.update(cited_brands(r["cited_urls"], tracked))
        if not recs:
            empty_answers += 1
        prompt_has_rec[r["prompt_id"]] |= bool(recs)
        if me in ments and isinstance(r.get("position"), int):
            positions.append(r["position"])
        if isinstance(r.get("searched"), bool):
            searched[r["searched"]][1] += 1
            searched[r["searched"]][0] += me in recs

    cells = defaultdict(list)
    for r in disc:
        cells[(r["prompt_id"], r["engine"], r["surface"], r["country"])].append(
            me in {norm(b) for b in r["recommended_brands"]})
    multi = [v for v in cells.values() if len(v) >= 2]
    unstable = [v for v in multi if 0 < sum(v) < len(v)]

    n = len(disc)
    totals = (sum(mention.values()), sum(cite.values()), sum(rec.values()))
    return {
        "n_answers": n,
        "n_prompts": len({r["prompt_id"] for r in disc}),
        "n_engines": len({r["engine"] for r in disc}),
        "mention": (mention[me], totals[0]),
        "cite": (cite[me], totals[1]),
        "rec": (rec[me], totals[2]),
        "coverage": (rec[me], n),
        "empty_answers": empty_answers,
        "empty_prompts": sorted(str(p) for p, ok in prompt_has_rec.items() if not ok),
        "unknown": [(display[k], c) for k, c in mention.most_common() if k not in tracked],
        "unstable": (len(unstable), len(multi)),
        "mean_position": (sum(positions) / len(positions)) if positions else None,
        "n_position": len(positions),
        "searched": dict(searched),
    }


def branded_report(runs):
    br = [r for r in runs if r["branded"]]
    wrong, total = [], 0
    for r in br:
        for c in r.get("claims") or []:
            total += 1
            if c.get("correct") is False:
                wrong.append((r["prompt_id"], r["engine"], r["surface"],
                              r["country"], c.get("field", "?"), c.get("text", "")))
    return len(br), total, wrong


def group_key(by):
    return {
        "engine": lambda r: r["engine"],
        "surface": lambda r: r["surface"],
        "country": lambda r: r["country"],
        "cohort": lambda r: r["_cohort"],
        "type": lambda r: r["_type"],
        "engine+surface": lambda r: f'{r["engine"]} / {r["surface"]}',
    }[by]


def group_table(out, title, by, runs, tracked, me):
    key = group_key(by)
    groups = defaultdict(list)
    for r in runs:
        groups[key(r)].append(r)
    if len(groups) < 2 and "untagged" in groups:
        return
    out.append(f"## {title}\n")
    out.append("| Group | Answers | Mention SOV | Citation SOV | Recommendation SOV | Answers recommending you |")
    out.append("|---|---|---|---|---|---|")
    for g in sorted(groups):
        gm = metrics(groups[g], tracked, me)
        if not gm["n_answers"]:
            continue
        cells = [show(pct(*gm[k]), *gm[k]).split(" ")[0] for k in ("mention", "cite", "rec", "coverage")]
        out.append(f"| {g} | {gm['n_answers']} | " + " | ".join(cells) + " |")
    out.append("")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("runs", help="runs.jsonl for this run set")
    ap.add_argument("--brand", required=True, help='"Name=domain.example"')
    ap.add_argument("--competitor", action="append", default=[],
                    help='"Name=domain.example", repeat per competitor')
    ap.add_argument("--prompts", help="prompts.csv, to split by cohort and type")
    ap.add_argument("--baseline", help="earlier runs.jsonl to compare against")
    ap.add_argument("--by", default="engine+surface",
                    choices=["engine", "surface", "country", "cohort", "type", "engine+surface"])
    args = ap.parse_args()

    name, domain = parse_brand(args.brand)
    me = norm(name)
    tracked = {me: (name, domain)}
    for c in args.competitor:
        cname, cdom = parse_brand(c)
        tracked[norm(cname)] = (cname, cdom)

    runs, problems, failures = load(args.runs)
    base = []
    if args.baseline:
        base, p2, bf = load(args.baseline)
        problems += p2
        failures += bf
    if problems:
        print("Fix these records first. Dropping them would skew the numbers.",
              file=sys.stderr)
        for p in problems[:30]:
            print("  " + p, file=sys.stderr)
        sys.exit(2)
    if not runs:
        sys.exit("No runs found.")

    tags = load_prompts(args.prompts) if args.prompts else {}
    apply_tags(runs, tags)
    apply_tags(base, tags)

    m = metrics(runs, tracked, me)
    out = []
    out.append(f"# AI visibility scores for {name}\n")
    nb, ncl, wrong = branded_report(runs)
    out.append(f"Non-branded answers: {m['n_answers']} across {m['n_prompts']} prompts. "
               f"Branded answers: {nb}.\n")
    if failures:
        out.append(f"Collection failures excluded from every rate: {len(failures)} "
                   f"({'; '.join(failures[:10])}{', ...' if len(failures) > 10 else ''}).\n")
    if len(tracked) == 1:
        out.append("No competitors were passed with --competitor, so citation share of voice "
                   "is 100% by construction. Add competitors with their domains.\n")

    out.append("## Share of voice, non-branded answers\n")
    out.append("| Measure | Value | Count / denominator |\n|---|---|---|")
    for label, key in (("Mention share of voice", "mention"),
                       ("Citation share of voice", "cite"),
                       ("Recommendation share of voice", "rec")):
        a, b = m[key]
        out.append(f"| {label} | {show(pct(a, b), a, b).split(' ')[0]} | {a} / {b} |")
    a, b = m["coverage"]
    out.append(f"| Answers that recommend {name} | {show(pct(a, b), a, b).split(' ')[0]} | {a} / {b} |")
    v = m["empty_answers"]
    out.append(f"| Vendorless answers (recommend nobody) | {show(pct(v, m['n_answers']), v, m['n_answers']).split(' ')[0]} | {v} / {m['n_answers']} |")
    out.append("")

    out.append("## Can this sample carry a rank?\n")
    cites = m["cite"][0]
    ok = m["n_answers"] >= 30 and cites >= 3 and m["n_engines"] >= 2
    out.append(f"Needs 30 answers, 3 citing answers and 2 engines. This run has "
               f"{m['n_answers']} answers, {cites} citing answers and {m['n_engines']} engine(s). "
               + ("It qualifies." if ok else "Too few to rank: show counts, not positions."))
    out.append("")

    group_table(out, f"By {args.by}", args.by, runs, tracked, me)
    if tags and args.by != "cohort":
        group_table(out, "By cohort", "cohort", runs, tracked, me)
    if tags and args.by != "type":
        group_table(out, "By prompt type", "type", runs, tracked, me)

    out.append("## Findings to act on\n")
    out.append(f"- Answers that recommend nobody: {m['empty_answers']} of {m['n_answers']}.")
    ep = m["empty_prompts"]
    out.append("- Prompts where no run recommended anyone, the cheapest wins: "
               + (", ".join(ep) if ep else "none"))
    u, mu = m["unstable"]
    out.append(f"- Unstable cells, where {name} is recommended in some runs and not others: "
               f"{u} of {mu} cells with repeat runs. Report these as unstable, not as wins or losses.")
    if m["searched"]:
        parts = []
        for flag, label in ((True, "with links, likely searched"), (False, "from memory")):
            if flag in m["searched"]:
                sa, sb = m["searched"][flag]
                parts.append(f"{label}: {sa}/{sb} recommend you")
        out.append("- Searched vs from memory, recommendations: " + "; ".join(parts) + ".")
    if m["unknown"]:
        top = ", ".join(f"{n_} ({c})" for n_, c in m["unknown"][:10])
        out.append(f"- Brands not on your tracked list, add them and rerun: {top}")
    else:
        out.append("- No untracked brands appeared.")
    if m["mean_position"] is not None:
        out.append(f"- Mean position when mentioned: {m['mean_position']:.1f} (n={m['n_position']}).")
    out.append("")

    out.append("## Branded accuracy\n")
    out.append(f"{nb} branded answers, {ncl} claims checked, {len(wrong)} wrong.\n")
    if wrong:
        out.append("| Prompt | Engine | Surface | Country | Field | Wrong claim |\n|---|---|---|---|---|---|")
        for w in wrong:
            out.append("| " + " | ".join(str(x) for x in w) + " |")
        out.append("")

    if base:
        bm = metrics(base, tracked, me)
        out.append("## Change from baseline\n")
        out.append(f"Baseline: {bm['n_answers']} answers. This run: {m['n_answers']} answers.\n")
        out.append("| Measure | Baseline | This run | Change |\n|---|---|---|---|")
        for label, k in (("Mention SOV", "mention"), ("Citation SOV", "cite"),
                         ("Recommendation SOV", "rec"), ("Answers recommending you", "coverage")):
            old, new = pct(*bm[k]), pct(*m[k])
            ch = "n/a" if old is None or new is None else f"{(new - old) * 100:+.1f} pts"
            fo = "n/a" if old is None else f"{old * 100:.1f}%"
            fn = "n/a" if new is None else f"{new * 100:.1f}%"
            out.append(f"| {label} | {fo} | {fn} | {ch} |")
        _, _, bwrong = branded_report(base)
        out.append(f"| Wrong branded claims | {len(bwrong)} | {len(wrong)} | {len(wrong) - len(bwrong):+d} |")
        out.append("")
        bu, bmu = bm["unstable"]
        out.append(f"Run-to-run swing in the baseline: {bu} of {bmu} repeat cells were unstable. "
                   "Call a change real only when it is larger than this swing and holds in a second rerun.\n")

    out.append("## Counting rules\n")
    out.append("- Only non-branded answers feed share of voice.")
    out.append("- A brand counts once per answer. A recommended brand also counts as mentioned.")
    out.append("- Citation share counts answers citing a tracked brand's own domain, over tracked brands only.")
    out.append("- An answer that recommends nobody adds nothing to the recommendation denominator.")
    out.append("- Collection failures are excluded before scoring, not counted as zeros.")
    print("\n".join(out))


if __name__ == "__main__":
    main()
