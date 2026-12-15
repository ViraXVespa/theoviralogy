#!/usr/bin/env python3
"""Backport derivation — derive one session's ledger from its published page alone.

Usage: derive-session-page.py <page.html> <session:int> <out.json> [ordinal:int] [coverage-clause] [role-decisions.json]

The derivation ordinal (this programme's order: 6, 5, 1, 2, 3, 4) defaults
from the session number via ORDER below; pass it explicitly to override.
The optional coverage clause is a session-specific sentence inserted into
the provenance coverage string (e.g. naming stage-sized gaps, as Session
5's ledger carries) so no derived ledger's provenance needs hand-correcting.
The optional role-decisions file is a JSON object mapping a beat id to
{"role": ..., "evidence": ...} for beats at the ambiguous (B1, micro) pair:
the derivation decides each such beat on its own evidence (named in the
file) and passes the decisions here; the builder applies them and records
them in the provenance note. A (B1, micro) beat with no decision passed
still aborts the run, as before. Decisions are consulted only for beats
at that pair in this page's tour.

The page's own tour sequence for a session is the subsequence of its embedded
ledger block (line 190) whose sess equals window.__SESSION — the page's own
filter (seq.filter(e=>e.sess===window.__SESSION)). Block order is preserved.

The emitted record mirrors graph/data/ledger-source.json's shape. The page
carries `class` and the derived `kind`, not `role`: role is recovered by
inverting the ledger spec's kind rule (temporalists-session7-ledger-spec.md
section 1) over the attested role vocabulary. The inversion is unique for
every (class, kind) pair except (B1, micro) — item vs correction — which
this script refuses to guess: it aborts and names the beat, unless the
derivation passes a role decision for that beat (see Usage), in which case
the decision is applied and the provenance note states the population
found and the decisions taken, in place of the absence the note states
when the pair does not occur.
"""
import json, re, sys

ROLE_BY_CLASS_KIND = {
    ("B1", "monument"): "verdict",
    ("B1", "standard"): "ruling",
    ("B2", "standard"): "filing",
    ("B3", "monument"): "arbitration",
    ("B3", "stage"): "transition",
    ("B4", "monument"): "adoption",
    ("B4", "micro"): "event",
    ("B5", "micro"): "delivery",
}
AMBIGUOUS = {("B1", "micro"): ("item", "correction")}
ORDER = {6: 1, 5: 2, 1: 3, 2: 4, 3: 5, 4: 6}

def main():
    page_path, sess, out_path = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    ordinal = int(sys.argv[4]) if len(sys.argv) > 4 else ORDER[sess]
    clause = sys.argv[5] if len(sys.argv) > 5 else ""
    decisions = {}
    if len(sys.argv) > 6:
        decisions = json.load(open(sys.argv[6]))
        for bid, d in decisions.items():
            if d.get("role") not in ("item", "correction") or not d.get("evidence"):
                sys.exit(f"BAD ROLE DECISION: {bid} must carry a role in "
                         f"{AMBIGUOUS[('B1', 'micro')]} and its evidence, named.")
    html = open(page_path).read()
    lines = html.split("\n")
    block_line = next(i for i, l in enumerate(lines) if '"id":"s0-' in l)
    raw = lines[block_line]
    block = json.loads(raw[raw.index("["):raw.rindex("]") + 1])
    tour = [b for b in block if b["sess"] == sess]
    assert tour, f"no beats for session {sess}"
    beats = []
    decided = []
    for k, b in enumerate(tour, 1):
        key = (b["class"], b["kind"])
        if key in AMBIGUOUS:
            d = decisions.get(b["id"])
            if d is None:
                sys.exit(f"ROLE UNDERIVABLE: {b['id']} is {key}; the page does not "
                         f"distinguish {AMBIGUOUS[key]} — denominate, do not guess.")
            role = d["role"]
            decided.append((b["id"], role, d["evidence"]))
        else:
            role = ROLE_BY_CLASS_KIND[key]
        beats.append({
            "sess": sess,
            "stage": b["stage"],
            "cls": b["class"],
            "role": role,
            "label": b["label"],
            "t_precision": b["t_precision"],
            "t": b["t"],
            "t_bracket": b["t_bracket"],
            "introduces": b["introduces"],
            "flows": [[f[0], f[1]] for f in b["flows"]],
            "halo": b["halo"],
            "citation": {
                "file": "graph/session-%d/index.html" % sess,
                "loc": "Tour ledger — %s, beat %d of %d" % (b["ctxLabel"], k, len(tour)),
                "anchor": '"id":"%s"' % b["id"],
                "line": block_line + 1,
            },
            "id": b["id"],
        })
    if decided:
        pair_note = ("%d beat%s in this ledger stand%s at that pair, the population "
                     "as found on the page; their roles were decided per beat on the "
                     "evidence named with each decision and applied by parameter, not "
                     "guessed: %s." % (
                         len(decided), "s" if len(decided) != 1 else "",
                         "" if len(decided) != 1 else "s",
                         "; ".join("%s -> %s (evidence: %s)" % d for d in decided)))
    else:
        pair_note = "no beat in this ledger stands at that pair."
    out = {
        "provenance": {
            "spec": "temporalists-session7-ledger-spec.md (amended) — backport derivation under the Holy Office's charge: the published page as sole source",
            "transcribed_by": "the Relay (DepthDriver HQ), theoviralogy backport programme, derivation %d of 6 (Session %d)" % (ordinal, sess),
            "coverage": "Session %d as its published page presents it — %d beats, the page's own tour sequence (graph/session-%d/index.html, window.__SESSION=%d, ledger block at line %d)%s; gaps denominated in the derivation report (relay-backport-session%d-derivation.md), not filled" % (sess, len(beats), sess, sess, block_line + 1, ("; " + clause) if clause else "", sess),
            "note": "One JSON record per beat, in ledger-source.json's shape. The page carries class and kind, not role: role is recovered by inverting the spec section 1 kind rule over the attested role vocabulary — unique for every (class, kind) pair except (B1, micro) (item vs correction), which the builder refuses rather than guesses; %s The page's emit-layer fields (gap_s, gap_bounds, gap_derived, dwell_s, dwell_s_by_stop, flight_s, ctxLabel) are not carried; ctxLabel names the beat's division in its citation. Flows are carried as pairs; the page's third flow element is a per-pair ordinal stamped at emit and is not carried. Citations resolve into the page itself: file, line, and the beat's id token as anchor." % pair_note,
        },
        "beats": beats,
    }
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(f"derived {len(beats)} beats for session {sess} -> {out_path}")

if __name__ == "__main__":
    main()
