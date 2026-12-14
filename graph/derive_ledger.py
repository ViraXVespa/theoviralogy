#!/usr/bin/env python3
"""
The derivation — theoviralogy Session 7, plan step 3.

Reads graph/data/ledger-source.json (the Relay's transcription, every entry
cited and cite-resolved) and graph/data/curve-params.json (the curve's
parameters, derivation inputs owned by the Editors), and emits exactly one
artefact: graph/data/ledger.json, per the emission interface in
relay-derivation-design.md.

Derivation rules (temporalists-session7-ledger-spec.md, amended):
- Kind derives from class + role (section 1): monument = B3 arbitration |
  B1 verdict | B4 adoption; stage = other B3; standard = B2 filing |
  B1 ruling; else micro.
- Order (section 3): by attested time; imprecise beats (bracketed lower
  bound floored at the running position; session precision at the running
  position) keep the record's sequence. Re-running on the same source
  reproduces the artefact byte for byte (no run timestamp is emitted).
- Gap triple (section 4): gap_s is the priced gap before each beat —
  exact where both endpoints are precise; the attested lower bound where
  an endpoint is bracketed (both bounds carried in gap_bounds); 0 where
  an endpoint is session precision. gap_derived is false only where the
  gap is read exactly from two precise endpoints.
- Flows carry the arc (the count of earlier beats flowing the same pair),
  computed here so the shell is a pure reader.
- Durations per depth stop are computed from the emitted ledger and the
  curve parameters: dwell(i) = base(kind(i)) + curve(gap(i)) for
  presented beats; a span of hidden beats elapses as curve over the
  span's priced real gap (the sum of its beats' gap_s). The printed
  figures price the tour as screened (the Holy Office's ruling on step
  5's first divergence): the span before the first presented beat —
  cut from the screen entire by the Editors' edit — stands in no
  printed figure, and each figure includes the page's seven reader
  separators at the stage base (named in the artefact's
  durations_note).
- The flight term (the settlement, editors-session7-edit.md §3): a
  scope-change beat's price carries its flight — price = base(kind) +
  curve(gap) + min(flight, flight_cap_s), the cap one maximum for
  motion across the edit. The duration computation carries the term
  and names any beat whose flight exceeds the cap as a flight defect.
  The transcription carries no flight for any beat (flight is not a
  property of the record — see the artefact's flight_note), so every
  emitted beat's flight_s is null and no flight term stands in the
  printed durations: the derivation never invents a flight.
"""
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE / "data/ledger-source.json"
PARAMS = HERE / "data/curve-params.json"
OUT = HERE / "data/ledger.json"

STAGE_NAMES = {
    0: "The Greater Canon",
    1: ["The Summons", "The Interpretations", "The Rebuttal Round", "The Arbitration", "The Output"],
    2: ["The Canonization", "The Interpretations", "The Debate", "The Arbitration", "The Output"],
    3: ["The Specimen", "The Rebuild", "The Correction", "The Output"],
    4: ["The Summons", "The Collation", "The Debate", "The Arbitration", "The Output"],
    5: ["The Summons", "The Interpretations", "The Arbitration", "The Remedies Build",
        "The Author's Review", "The Fix Pass"],
}
S6_ROUNDS = {0: "The Summons", 1: "The Interpretations", 14: "The Combined Discussion",
             15: "The Arbitration", 16: "The Output"}
S7_ROUNDS = {1: "The Interpretations", 2: "The Crossover", 3: "The Combined Discussion",
             4: "The Arbitration", 5: "The Build"}

def ctx_label(b):
    sess, stage = b["sess"], b["stage"]
    if sess == 0:
        return "The Greater Canon"
    if sess == 6:
        name = S6_ROUNDS.get(stage, "The Crossover Round")
        return f"Session 6 · {name}"
    if sess == 7:
        if stage == 0:
            if b["cls"] == "B4":
                return "Session 7 · The Afternoon's Builds"
            if b["cls"] == "B3":
                return "Session 7 · The Summons"
            return "Session 7 · §IX — The Afternoon's Notes"
        return f"Session 7 · {S7_ROUNDS[stage]}"
    return f"Session {sess} · {STAGE_NAMES[sess][stage]}"

def kind_of(b):
    if (b["cls"] == "B3" and b["role"] == "arbitration") or \
       (b["cls"] == "B1" and b["role"] == "verdict") or \
       (b["cls"] == "B4" and b["role"] == "adoption"):
        return "monument"
    if b["cls"] == "B3":
        return "stage"
    if b["cls"] == "B2" or (b["cls"] == "B1" and b["role"] == "ruling"):
        return "standard"
    return "micro"

def window(b):
    """Attested time window [lo, hi] as datetimes, or None (session precision)."""
    if b["t_precision"] in ("minute", "second"):
        t = datetime.fromisoformat(b["t"])
        return (t, t)
    if b["t_precision"] == "bracketed":
        lo, hi = b["t_bracket"]
        return (datetime.fromisoformat(lo), datetime.fromisoformat(hi))
    return None

def main():
    src = json.loads(SRC.read_text(encoding="utf-8"))
    params = json.loads(PARAMS.read_text(encoding="utf-8"))
    bases = params["bases_s"]
    max_gap = params["max_gap_s"]
    flight_cap = params["flight_cap_s"]
    k = params["curve"]["k_s"]
    assert max_gap < bases["monument"], "MAX_GAP must be < base(monument)"
    def curve(gap_s):
        return max_gap * gap_s / (gap_s + k) if gap_s > 0 else 0.0

    beats = src["beats"]
    # --- order (spec section 3: by attested time, ties by record sequence) --
    # Precise beats key on their instant; window brackets on their attested
    # lower bound (floored at the running position); calendar-day brackets
    # and session-precision beats carry no intra-day ordering information
    # and inherit the running position, so the record's sequence governs.
    # The ledger is session-major, as the corpus itself is gathered.
    def is_day_bracket(b):
        if b["t_precision"] != "bracketed":
            return False
        lo, hi = b["t_bracket"]
        return lo[11:19] == "00:00:00" and hi[11:19] == "23:59:59" and lo[:10] == hi[:10]
    wins = [window(b) for b in beats]
    keys, last = [], None
    for b, w in zip(beats, wins):
        if b["t_precision"] in ("minute", "second"):
            key = w[0]
        elif b["t_precision"] == "bracketed" and not is_day_bracket(b):
            key = w[0] if last is None else max(w[0], last)
        else:
            key = last
        keys.append(key)
        if key is not None:
            last = key
    order = sorted(range(len(beats)),
                   key=lambda i: (beats[i]["sess"], keys[i] is not None, keys[i], i))
    beats = [beats[i] for i in order]
    wins = [wins[i] for i in order]

    # --- derive -------------------------------------------------------------
    out_beats = []
    arc_count = Counter()
    for i, b in enumerate(beats):
        if i == 0:
            gap_s, gap_bounds, gap_derived = 0, [0, 0], True
        else:
            w_prev, w_cur = wins[i - 1], wins[i]
            if w_prev is None or w_cur is None:
                gap_s, gap_bounds, gap_derived = 0, None, True
            else:
                lo = max(0.0, (w_cur[0] - w_prev[1]).total_seconds())
                hi = max(0.0, (w_cur[1] - w_prev[0]).total_seconds())
                exact = b["t_precision"] in ("minute", "second") and \
                        beats[i - 1]["t_precision"] in ("minute", "second")
                gap_s = lo if not exact else (w_cur[0] - w_prev[1]).total_seconds()
                gap_bounds = None if exact else [lo, hi]
                gap_derived = not exact
        flows = []
        for a, bb in b["flows"]:
            key = (a, bb)
            flows.append([a, bb, arc_count[key]])
            arc_count[key] += 1
        out_beats.append({
            "id": b["id"], "sess": b["sess"], "stage": b["stage"], "class": b["cls"],
            "kind": kind_of(b), "t": b["t"], "t_precision": b["t_precision"],
            "t_bracket": b["t_bracket"], "gap_s": gap_s, "gap_bounds": gap_bounds,
            "gap_derived": gap_derived, "label": b["label"], "ctxLabel": ctx_label(b),
            "introduces": b["introduces"], "flows": flows, "halo": b["halo"],
            "flight_s": b.get("flight_s"),
        })

    # --- durations per depth stop -------------------------------------------
    def grain(b):
        if b["kind"] == "monument":
            return 0
        if b["kind"] == "stage":
            return 0 if b["ctxLabel"] == "The Canon" else 1
        return 2 if b["kind"] == "standard" else 3
    # the flight term (edit §3): a beat whose carried flight exceeds the
    # cap is a flight defect, named here — a renderer's defect to
    # shorten, not a price to raise; its price carries the capped term.
    flight_defects = [b for b in out_beats
                      if b["flight_s"] is not None and b["flight_s"] > flight_cap]
    durations = []
    for depth in range(4):
        total, span_gap, presented = 0.0, 0.0, 0
        for b in out_beats:
            if grain(b) <= depth:
                if presented:
                    # the hidden span since the last presented beat elapses
                    total += curve(span_gap)
                # else: the span before the first presented beat was cut
                # from the screen entire (the Editors' edit) — the printed
                # figure prices the tour as screened, so it does not stand
                span_gap = 0.0
                total += bases[b["kind"]] + curve(b["gap_s"])
                if b["flight_s"] is not None:
                    total += min(b["flight_s"], flight_cap)
                presented += 1
            else:
                span_gap += b["gap_s"]
        total += curve(span_gap)
        # the page presents seven reader separators (the canon chapters)
        # at every depth, each dwelling at the stage base; they are the
        # reader's furniture, not the record's acts, so the ledger does
        # not count them — but the printed figure prices the tour as
        # screened, so their dwell stands in it (named in durations_note)
        total += 7 * bases["stage"]
        durations.append({"depth": depth, "presented": presented,
                          "duration_s": round(total, 3)})

    latest = max((w[1] for w in wins if w), default=None)
    artefact = {
        "provenance": {
            "spec": "temporalists-session7-ledger-spec.md (amended)",
            "coverage": "Sessions 0-7 complete — Session 7 through the build's steps "
                        "as landed at HEAD 2008a17; the closing re-derivation's own "
                        "acts and the witness set that follows stand outside the "
                        "count they complete",
            "coverage_statement": "graph/data/ledger-coverage.md",
            "freshness_owner": "the Relay",
            "coverage_closes": latest.date().isoformat() if latest else None,
        },
        "count": {
            "total": len(out_beats),
            "by_class": dict(sorted(Counter(b["class"] for b in out_beats).items())),
            "by_kind": dict(sorted(Counter(b["kind"] for b in out_beats).items())),
            "by_precision": dict(sorted(Counter(b["t_precision"] for b in out_beats).items())),
        },
        "definition": "A beat is one citable act of the record: a gathered act of the "
                      "Author (B1), a filing (B2), a stage transition (B3), a canon "
                      "event (B4), or a transfer the record names as an event (B5). "
                      "An entry whose source cannot be cited does not enter.",
        "custody_ceiling": "The finest citable record enumerates in the hundreds; the "
                           "finer grain — the message-level record of every desk "
                           "message and relay — lives in chat systems, not in citable "
                           "artefacts, and cannot enter under the provenance rule.",
        "curve": {"family": params["curve"]["family"], "form": params["curve"]["form"],
                  "bases_s": bases, "max_gap_s": max_gap, "k_s": k,
                  "max_span_s": max_gap, "flight_cap_s": flight_cap,
                  "max_total_dwell_s": max(bases.values()) + max_gap},
        "durations_per_depth": durations,
        "durations_note": "Printed durations price the tour as screened. Each "
                          "depth's figure includes the page's seven reader "
                          "separators (the canon chapters) at the stage base "
                          f"({bases['stage']} s each, {7 * bases['stage']} s per "
                          "tour): the page presents them at every depth, but "
                          "they are the reader's furniture, not the record's "
                          "acts, and the ledger's count does not include them. "
                          "The attested silence before the first presented beat "
                          "at each depth — cut from the screen entire by the "
                          "edit — stands in no printed figure.",
        "flight_note": "A scope-change beat's price carries its flight "
                       "(the settlement, editors-session7-edit.md §3): "
                       "price = base(kind) + curve(gap) + min(flight, "
                       f"{flight_cap} s), the flight cap printed in the curve "
                       "block as flight_cap_s — one maximum for motion across "
                       "the edit, the span's maximum and the flight's. The "
                       "derivation's duration computation carries the term, "
                       "and a beat whose flight exceeds the cap is named by "
                       "the derivation as a flight defect (a renderer's "
                       "defect to shorten, not a price to raise; the settle "
                       "allowance is not widened for the class). No beat in "
                       "this artefact carries a flight value — flight_s is "
                       "null on every beat, and no flight term stands in the "
                       "printed durations — because a beat's flight cannot "
                       "be derived from the record this ledger transcribes. "
                       "The page's flight is its settle-gated glide to the "
                       "beat's state (graph/shell.html): every node and the "
                       "camera approach their targets exponentially "
                       "(remaining distance multiplied by 0.845 per "
                       "16.667 ms), and the beat's clock opens only when "
                       "every visible node rests within 1.5 units of its "
                       "target and 0.02 of its alpha — the camera within "
                       "2 px and 0.01 of its target on stage and monument "
                       "beats — sustained for 18 frames, under a 6 s cap, "
                       "with entering nodes held 24 frames at their "
                       "stations under an expanded or focused scope. Its "
                       "duration is therefore a property of the resting "
                       "geometry the page's layout solver computes for the "
                       "states before and after the beat, of the visitor's "
                       "viewport, and of the display's frame cadence — "
                       "none of which the ledger carries (the ledger "
                       "carries a beat's introduced set, never its "
                       "geometry), and the transit relaxation that "
                       "dominates the measured flights has no closed form. "
                       "Flight is measured by the renderer at screening, "
                       "on the timed denomination, and the instrument "
                       "names a measured flight beyond the cap as a flight "
                       "defect there.",
        "beats": out_beats,
    }
    OUT.write_text(json.dumps(artefact, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"derived {len(out_beats)} beats -> {OUT}")
    print("count:", artefact["count"])
    print("durations:", durations)
    carried = [b["id"] for b in out_beats if b["flight_s"] is not None]
    print(f"flights: {len(carried)} beat(s) carry a flight value; "
          f"{len(flight_defects)} flight defect(s) over the {flight_cap} s cap")
    for b in flight_defects:
        print(f"FLIGHT DEFECT {b['id']}: flight {b['flight_s']} s exceeds "
              f"the {flight_cap} s cap — a renderer's defect to shorten, "
              f"not a price to raise")

if __name__ == "__main__":
    main()
