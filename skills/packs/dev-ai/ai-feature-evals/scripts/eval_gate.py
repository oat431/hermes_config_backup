"""Compare an eval run with the accepted baseline. Exit code 1 means: don't merge.

    python eval_gate.py baseline.jsonl current.jsonl --max-drop 0.02

One JSON object per line, one line per case:

    {"case": "price-01", "group": "thai", "golden": true, "scores": {"facts": 1, "format": 1}}

Scores run from 0 to 1. "golden" marks a case that may never fail.
"""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path


def load(path):
    rows = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    if not rows:
        sys.exit(f"{path}: no cases")
    cases = {row["case"]: row for row in rows}
    if len(cases) != len(rows):
        sys.exit(f"{path}: a case name is used twice")
    return cases


def means(cases):
    """Mean for each (group, metric), so that a weak group can't hide in the average."""
    values = defaultdict(list)
    for row in cases.values():
        for metric, score in row["scores"].items():
            values["all", metric].append(score)
            values[row.get("group", "none"), metric].append(score)
    return {key: (sum(v) / len(v), len(v)) for key, v in values.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("baseline")
    parser.add_argument("current")
    parser.add_argument("--max-drop", type=float, default=0.02, help="largest accepted drop of a mean")
    args = parser.parse_args()
    before, now = load(args.baseline), load(args.current)
    problems = []

    if missing := sorted(before.keys() - now.keys()):
        problems.append(f"{len(missing)} cases weren't run: {', '.join(missing[:5])}")

    for name, row in now.items():
        failed = [metric for metric, score in row["scores"].items() if score < 1]
        if row.get("golden") and failed:
            problems.append(f"golden case failed: {name} ({', '.join(failed)})")

    # Compare the same cases only. New ones have nothing to be compared with.
    shared = before.keys() & now.keys()
    old = means({name: before[name] for name in shared})
    new = means({name: now[name] for name in shared})
    print(f"{'group':<14}{'metric':<14}{'cases':>6}{'before':>9}{'now':>9}{'change':>9}")
    for key in sorted(old):
        if key not in new:
            problems.append(f"metric is gone: {key[0]} / {key[1]}")
            continue
        (was, _), (is_now, count) = old[key], new[key]
        print(f"{key[0]:<14}{key[1]:<14}{count:>6}{was:>9.3f}{is_now:>9.3f}{is_now - was:>+9.3f}")
        if was - is_now > args.max_drop + 1e-9:
            problems.append(f"worse: {key[0]} / {key[1]} by {was - is_now:.3f}")

    print(f"\n{len(now)} cases, {len(now.keys() - before.keys())} new")
    for problem in problems:
        print("FAIL", problem)
    if not problems:
        print("OK")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
