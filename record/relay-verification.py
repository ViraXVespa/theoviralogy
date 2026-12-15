#!/usr/bin/env python3
"""
REBUILT VERIFICATION — the cure for verification (a)'s self-resolution
defect (build report, Addendum 2), executed at Session 7's closing
re-derivation under the amended ledger spec §2/§5.4 and the Office's
assignment: "citation lines attested independently of the transcription
builder's own lookup, resolved against the corpus of record by path."

How this pass differs mechanically from the pass it replaces
(relay-cite-resolution.py):

1. BY PATH, NEVER BY LOOKUP. The old builder derived each citation's
   `line` by searching the cited file for the entry's anchor, and the
   old pass then checked the anchor against that derived line — the
   builder's own lookup run backwards, true by construction. This pass
   shares no code with the builder and never searches a file for an
   anchor. It takes the citation AS RECORDED in the source — file, line,
   anchor as three independent claims — opens the cited file by its
   path, reads the recorded line, and tests the claims against what
   stands there. A line recorded wrong (wrong file, wrong line, a file
   changed under a recorded line) fails here even though the builder
   could never have produced it and the old pass could never have
   caught it.
2. TIME ATTESTATION, DENOMINATED. The old pass verified a calendar-day
   bracket's date against the WHOLE cited file's text — a file-level
   resolution wearing a line-level claim. This pass denominates every
   time check: STRONG (the attestation stands on the recorded line, or,
   for a day bracket, on the heading line that opens the recorded
   line's section), FILE (a day bracket's date attested somewhere in
   the cited file, but not at the cited place — reported as the weaker
   denomination it is), or NONE (strike). The verdict carries the
   denomination counts in the open.
3. STRUCTURE AND DISCIPLINE the old pass never checked: IDs unique and
   gapless per (session, class) — a renumbering cannot pass silently;
   precision/shape consistency (bracketed entries carry a bracket and
   no instant; minute/second entries carry an instant; git is cited by
   B4 alone at second precision).
4. IT DOES NOT REWRITE THE SOURCE. The old pass struck by deleting
   entries from the artefact in place, leaving a side file as the only
   record. This pass emits a verdict and a strikes report
   (relay-verification-report.json); disposition of any strike is a
   stated act on the record, never a side effect of the check.

Checks per entry (100% of entries, old and new):
  - git citation: class is B4; the commit stands in the pub repo's log;
    its committer timestamp equals the entry's t at second precision.
  - file citation: the file exists by path; the recorded line is in
    range; the anchor occurs ON the recorded line.
  - minute: the entry's HH:MM occurs on the recorded line.
  - window bracket (explicit bounds, incl. the custody read's stated
    bounds): both endpoint HH:MM occur on the recorded line.
  - ten-minute block (the corpus's "~HH:Mx" approximations): the "~"
    token for the block occurs on the recorded line.
  - calendar-day bracket: the date is attested STRONG or FILE as above;
    attested nowhere in the cited file is a strike.
  - session precision claims no time; the anchor on the recorded line
    is the whole attestation.

A limit, stated on the pass's face: the citation's `loc` is the
transcriber's prose name for the cited place; it is not mechanically
resolvable and this pass does not pretend to check it. The read-back
(verification (b)) is the instrument that reads loc against the record.
"""
import json, re, subprocess, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

THEO = Path.home() / "workspace/theoviralogy"
PUB = Path.home() / "workspace/theoviralogy-pub"
SRC = PUB / "graph/data/ledger-source.json"
REPORT = THEO / "relay-verification-report.json"
CST = timezone(timedelta(hours=-6))

data = json.loads(SRC.read_text(encoding="utf-8"))
beats = data["beats"]

# ---- git map (the admitted source, B4 only) --------------------------------
git = {}
out = subprocess.run(["git", "-C", str(PUB), "log", "--format=%H%x09%cI"],
                     capture_output=True, text=True)
for line in out.stdout.strip().split("\n"):
    if not line.strip():
        continue
    h, ci = line.split("\t")
    git[h] = datetime.fromisoformat(ci).astimezone(CST).strftime("%Y-%m-%dT%H:%M:%S") + "-06:00"

# ---- cited files, read by path ----------------------------------------------
cache = {}
def lines_of(fname):
    if fname not in cache:
        p = THEO / fname
        cache[fname] = p.read_text(encoding="utf-8").split("\n") if p.exists() else None
    return cache[fname]

def section_head_line(ls, lineno):
    """The heading line that opens the section containing `lineno`
    (1-based): the nearest line at or above it starting with '#'."""
    for i in range(lineno - 1, -1, -1):
        if ls[i].startswith("#"):
            return ls[i]
    return ""

# ---- ID discipline ------------------------------------------------------------
from collections import Counter, defaultdict
ids = [b["id"] for b in beats]
id_problems = []
if len(set(ids)) != len(ids):
    id_problems.append("duplicate IDs present")
seqs = defaultdict(list)
for b in beats:
    m = re.fullmatch(r"s(\d+)-b(\d+)-(\d+)", b["id"])
    if not m or int(m.group(1)) != b["sess"] or "B" + m.group(2) != b["cls"]:
        id_problems.append(f"{b['id']}: id does not parse against its sess/cls")
    else:
        seqs[(b["sess"], b["cls"])].append(int(m.group(3)))
for k, v in sorted(seqs.items()):
    if sorted(v) != list(range(1, len(v) + 1)):
        id_problems.append(f"{k}: suffixes not gapless from 1: {sorted(v)}")

# ---- per-entry resolution -----------------------------------------------------
verdicts, strikes = [], []
denom = Counter()
for b in beats:
    cit = b["citation"]
    reasons = []
    level = None
    prec = b["t_precision"]
    # precision/shape discipline
    if prec == "bracketed" and (b["t"] is not None or not b["t_bracket"]):
        reasons.append("bracketed entry without a bracket / with an instant")
    if prec in ("minute", "second") and not b["t"]:
        reasons.append(f"{prec} entry without an instant")
    if prec == "session" and b["t"] is not None:
        reasons.append("session entry carrying an instant")
    if cit["file"] == "theoviralogy-pub (git)":
        if b["cls"] != "B4":
            reasons.append("git citation on a non-B4 entry (git is admitted for B4 alone)")
        else:
            h = cit["loc"].replace("commit ", "")
            if h not in git:
                reasons.append(f"commit {h[:12]} not in the pub repo's log")
            elif git[h] != b["t"]:
                reasons.append(f"committer time {git[h]} != entry t {b['t']}")
            elif prec != "second":
                reasons.append("git entry not at second precision")
            else:
                level = "STRONG"
    else:
        ls = lines_of(cit["file"])
        if ls is None:
            reasons.append(f"cited file missing by path: {cit['file']}")
        elif cit["line"] is None or not (1 <= cit["line"] <= len(ls)):
            reasons.append(f"recorded line {cit['line']} out of range in {cit['file']}")
        elif cit["anchor"] not in ls[cit["line"] - 1]:
            reasons.append(f"anchor not on recorded line {cit['line']} of {cit['file']}")
        else:
            line = ls[cit["line"] - 1]
            if prec == "minute":
                if b["t"][11:16] not in line:
                    reasons.append(f"minute {b['t'][11:16]} not attested on recorded line")
                else:
                    level = "STRONG"
            elif prec == "second":
                reasons.append("second precision claimed on a non-git citation")
            elif prec == "bracketed":
                lo, hi = b["t_bracket"]
                d_lo, d_hi = datetime.fromisoformat(lo), datetime.fromisoformat(hi)
                if lo[11:19] == "00:00:00" and hi[11:19] == "23:59:59" and lo[:10] == hi[:10]:
                    date = lo[:10]
                    if date in line or date in section_head_line(ls, cit["line"]):
                        level = "STRONG"
                    elif date in "\n".join(ls):
                        level = "FILE"
                    else:
                        reasons.append(f"bracket day {date} attested nowhere in cited file")
                elif (d_hi - d_lo).total_seconds() == 599 and d_lo.minute % 10 == 0:
                    if ("~" + lo[11:15]) not in line:
                        reasons.append("ten-minute block not attested by a ~ token on recorded line")
                    else:
                        level = "STRONG"
                else:
                    if lo[11:16] not in line or hi[11:16] not in line:
                        reasons.append("bracket endpoints not both attested on recorded line")
                    else:
                        level = "STRONG"
            elif prec == "session":
                level = "STRONG"
    if level:
        denom[level] += 1
    v = {"id": b["id"], "time_denomination": level}
    if reasons:
        v["strike_reasons"] = reasons
        strikes.append({"id": b["id"], "label": b["label"], "reasons": reasons,
                        "citation": {k: cit[k] for k in ("file", "loc", "line")}})
    verdicts.append(v)

report = {
    "pass": "rebuilt verification (relay-verification.py) — closing re-derivation",
    "entries_checked": len(beats),
    "kept": len(beats) - len(strikes),
    "struck": len(strikes),
    "time_denominations": dict(denom),
    "id_discipline": id_problems if id_problems else "IDs unique; suffixes gapless per (session, class)",
    "strikes": strikes,
    "verdicts": verdicts,
}
REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"rebuilt verification: {len(beats)} checked, {len(beats) - len(strikes)} kept, "
      f"{len(strikes)} struck; time denominations: {dict(denom)}")
print("id discipline:", report["id_discipline"])
for s in strikes:
    print(" STRIKE", s["id"], "—", "; ".join(s["reasons"]))
sys.exit(1 if (strikes or id_problems) else 0)
