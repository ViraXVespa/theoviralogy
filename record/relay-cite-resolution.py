#!/usr/bin/env python3
"""
Cite-resolution pass — verification (a) of the amended ledger spec.

Reads ONLY graph/data/ledger-source.json, the cited files, and the pub
repo's git log. For 100% of entries it verifies:
  - the cited file exists; the cited line exists; the retained anchor
    occurs on the cited line (the anchor is the attested text);
  - minute precision: the cited line carries the entry's HH:MM;
  - second precision (git only, B4 only): the commit exists and its
    committer timestamp equals the entry's t at second precision (CST);
  - bracketed: a calendar-day bracket's date is attested in the cited
    file; a window bracket's two endpoint HH:MM strings occur on the
    cited line (the corpus's own "~HH:Mx" approximations and the custody
    read's stated bounds);
  - session precision claims no time; the anchor on the cited line is
    the attestation.
An entry failing any check is STRUCK — removed from the source, never
repaired — and every strike is written to relay-strikes.json with its
reason.
"""
import json, re, subprocess, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

THEO = Path.home() / "workspace/theoviralogy"
PUB = Path.home() / "workspace/theoviralogy-pub"
SRC = PUB / "graph/data/ledger-source.json"
CST = timezone(timedelta(hours=-6))

data = json.loads(SRC.read_text(encoding="utf-8"))
beats = data["beats"]

git = {}
out = subprocess.run(["git", "-C", str(PUB), "log", "--format=%H%x09%cI"],
                     capture_output=True, text=True)
for line in out.stdout.strip().split("\n"):
    h, ci = line.split("\t")
    git[h] = datetime.fromisoformat(ci).astimezone(CST).strftime("%Y-%m-%dT%H:%M:%S") + "-06:00"

cache = {}
def lines_of(fname):
    if fname not in cache:
        p = THEO / fname
        cache[fname] = p.read_text(encoding="utf-8").split("\n") if p.exists() else None
    return cache[fname]

kept, strikes = [], []
for b in beats:
    cit = b["citation"]
    reason = None
    if cit["file"] == "theoviralogy-pub (git)":
        if b["cls"] != "B4":
            reason = "git citation on a non-B4 entry (git is admitted for B4 alone)"
        else:
            h = cit["loc"].replace("commit ", "")
            if h not in git:
                reason = f"commit {h[:12]} not in the pub repo's log"
            elif git[h] != b["t"]:
                reason = f"committer time {git[h]} != entry t {b['t']}"
            elif b["t_precision"] != "second":
                reason = "git entry not at second precision"
    else:
        ls = lines_of(cit["file"])
        if ls is None:
            reason = f"cited file missing: {cit['file']}"
        elif cit["line"] is None or cit["line"] > len(ls):
            reason = f"cited line {cit['line']} out of range in {cit['file']}"
        elif cit["anchor"] not in ls[cit["line"] - 1]:
            reason = f"anchor not on cited line {cit['line']} of {cit['file']}"
        else:
            prec = b["t_precision"]
            if prec == "minute":
                hhmm = b["t"][11:16]
                if hhmm not in ls[cit["line"] - 1]:
                    reason = f"minute {hhmm} not attested on cited line"
            elif prec == "bracketed":
                lo, hi = b["t_bracket"]
                line = ls[cit["line"] - 1]
                d_lo = datetime.fromisoformat(lo)
                d_hi = datetime.fromisoformat(hi)
                if lo[11:19] == "00:00:00" and hi[11:19] == "23:59:59" and lo[:10] == hi[:10]:
                    # calendar-day bracket: the date must be attested in the file
                    if lo[:10] not in "\n".join(ls):
                        reason = f"bracket day {lo[:10]} not attested in cited file"
                elif (d_hi - d_lo).total_seconds() == 599 and d_lo.minute % 10 == 0:
                    # ten-minute block: the corpus's "~HH:Mx" / "~HH:MM" token
                    if ("~" + lo[11:15]) not in line:
                        reason = "ten-minute block not attested by a ~ token on cited line"
                else:
                    # explicit bounds: both endpoint times on the cited line
                    if lo[11:16] not in line or hi[11:16] not in line:
                        reason = "bracket endpoints not both attested on cited line"
            elif prec == "second":
                reason = "second precision claimed on a non-git citation"
    if reason:
        strikes.append({"id": b["id"], "label": b["label"], "reason": reason,
                        "citation": {k: cit[k] for k in ("file", "loc", "line")}})
    else:
        kept.append(b)

data["beats"] = kept
SRC.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
(THEO / "relay-strikes.json").write_text(
    json.dumps(strikes, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"cite-resolution: {len(kept)} kept, {len(strikes)} struck of {len(beats)}")
for s in strikes:
    print(" STRIKE", s["id"], "—", s["reason"])
