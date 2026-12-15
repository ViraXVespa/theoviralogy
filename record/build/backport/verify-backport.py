#!/usr/bin/env python3
"""Backport verification pass — independent of the derivation builder.

Resolves 100% of a derived backport ledger's citations against its published
page: the cited line must carry the beat's id-token anchor, and the page beat
found there must match the derived record on every carried field. Re-derives
each beat's kind from (cls, role) by the ledger spec's rule and compares it
to the page's kind. Checks ID uniqueness and per-class counter gaplessness.
An entry failing resolution is struck on this pass's report, never repaired.
"""
import json, re, sys
from collections import Counter, defaultdict

def kind_of(cls, role):
    if cls == "B3" and role == "arbitration": return "monument"
    if cls == "B1" and role == "verdict": return "monument"
    if cls == "B4" and role == "adoption": return "monument"
    if cls == "B3": return "stage"
    if cls == "B2" or (cls == "B1" and role == "ruling"): return "standard"
    return "micro"

def main():
    ledger_path, page_path = sys.argv[1], sys.argv[2]
    derived = json.load(open(ledger_path))["beats"]
    lines = open(page_path).read().split("\n")
    kept, struck = [], []
    seen = set()
    counters = defaultdict(list)
    for b in derived:
        cit = b["citation"]
        problems = []
        if b["id"] in seen: problems.append("duplicate id")
        seen.add(b["id"])
        counters[b["cls"]].append(int(b["id"].split("-")[-1]))
        line = lines[cit["line"] - 1] if 0 < cit["line"] <= len(lines) else ""
        if cit["anchor"] not in line:
            problems.append("anchor not on cited line")
            struck.append((b["id"], problems)); continue
        block = json.loads(line[line.index("["):line.rindex("]") + 1])
        pb = next((x for x in block if x["id"] == b["id"]), None)
        if pb is None:
            problems.append("id absent from page block")
        else:
            for dk, pk in [("stage","stage"),("cls","class"),("label","label"),
                           ("t","t"),("t_precision","t_precision"),
                           ("t_bracket","t_bracket"),("introduces","introduces"),
                           ("halo","halo")]:
                if b[dk] != pb[pk]: problems.append(f"{dk} mismatch")
            if b["flows"] != [[f[0], f[1]] for f in pb["flows"]]:
                problems.append("flows mismatch (as pairs)")
            if kind_of(b["cls"], b["role"]) != pb["kind"]:
                problems.append("kind re-derivation != page kind")
            if b["sess"] != pb["sess"]: problems.append("sess mismatch")
        (struck if problems else kept).append((b["id"], problems) if problems else b["id"])
    gapless = all(sorted(v) == list(range(1, len(v) + 1)) for v in counters.values())
    print(f"checked {len(derived)} · kept {len(kept)} · struck {len(struck)}")
    print("per-class counters:", dict(counters and {k: (min(v), max(v), len(v)) for k, v in sorted(counters.items())}))
    print("counters gapless per class:", gapless)
    for s in struck: print("STRUCK:", s)
    sys.exit(1 if struck or not gapless else 0)

if __name__ == "__main__":
    main()
