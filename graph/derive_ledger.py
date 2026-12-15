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
- The narration floor (edit §3, settled on the depth-2 screening's
  evidence): a presented beat that shows a story prices at least
  narration_floor_s — dwell = max(price, floor) for story-carrying
  beats; beats showing no story are untouched. Each beat's floored
  dwell is printed in the artefact as dwell_s, the durations re-derive
  from the printed dwells, and the page prices from the same printed
  values (the shell's dwellFor reads dwell_s). The page's explanation
  layer is the story authority; the derivation's storyless set below
  is verified against it by the full narration scan (every presented
  beat at grain 3, the page's own truth test — the same `e.x` the
  story card stands on). A beat the scan names storyless is entered
  in STORYLESS by identity and the floor leaves it untouched.
  THE FLOOR'S DOMAIN, AMENDED (the build response, R2 — filed on the
  Beatists' landing test: ten cold sittings, ten ATTENTION BROKE,
  the deep cuts breaking as COMPRESSED BORE in bookkeeping stretches
  where receipts and deliveries stood floored at story prices — 828
  of 881 beats floored): "shows a story" is denominated by class and
  role. Every non-B5 beat shows a story, and a B5 interaction does
  (a conversation is a story); a B5 delivery does not — a delivery
  is a transmission, and it prices as traffic: (base + curve) at the
  cut's register, the floor skipped, the ceiling still applied. Her
  acts (B1) are floored as ever; the floor's figure does not move.
- The cut registers (edit §6, the settlement of the withdrawn
  questions): each depth stop is a different cut of the same record
  and carries its own pacing register — one multiplier on
  (base(kind) + curve(gap)), applied in the order register -> floor
  -> flight -> ceiling: dwell at a stop = min(max((base + curve) *
  register, floor when the beat shows a story) + flight term,
  ceiling), the ceiling being base(monument) + max_gap (7.7 s). The
  registers stand in curve-params.json, indexed by depth stop: the
  Glance 0.75 (the timeslot cut), the Families 1.0 (the reference
  cut — §3's table stands as its table), the Story 1.0, the Web 1.0,
  the Record 1.25 (the extended edition). The floor, the ceiling, and
  the flight cap are cut-invariant. Each beat's dwell is printed at
  every stop as dwell_s_by_stop; dwell_s carries the reference
  cut's figure, the single dwell existing readers join by. The
  printed durations price each cut from its own stop's dwells.
- Processions (the build response, R1): a denominated round — a
  maximal company of same-session, same-context beats in one of the
  record's roll-call families (interpretation filings, crossovers,
  discussion filings, points reviews, ballots), read from the
  labels' own patterns, at least four members from at least four
  distinct seats — is denominated here, on the derived order: each
  member carries `procession` (the round's id), `seat` (its seat's
  name as its label gives it) and `proc_label` (the round's
  denomination: the members' shared label template with the seat
  slot filled by "each church", where the labels share one; else
  the round's context and family). A beat the record types with a
  distinction — an Author act, a canon event, a monument or stage
  beat, a schism, a correction, a false start — is never a member:
  it presents individually at every stop. The denomination changes
  no price and no presented set in this artefact; the shell's tour
  compresses the members into a passage at stops 0–3 (the Record,
  stop 4, presents every member whole).
- Runs (pair 15 — the successor to R1): the response proving pass
  found the general law the processions were one instance of — any
  maximal run of same-shape beats presented at uniform weight
  breaks attention — so compression is denominated by SHAPE itself.
  A beat's label TEMPLATE slots its variable parts (seat names,
  quoted spans, file and beat identifiers, issue references,
  numerals); a RUN is a chain of >=4 non-distinguished beats in one
  session sharing one template, chain links separated by at most
  six intervening beats, so a run's distinguished beats present
  individually inside its span and the run spans them — the shape
  is the stretch, the distinctions keep their stage. Distinguished
  beats are never members: Author acts (B1), monuments, the
  schism-typed beats, and correction-typed beats (the shell's acted
  shapes — false starts and reverts). Canonization-class is read
  as the adoption-typed monuments among the B4s, so a B4 event
  beat may be a member. Stage announcements (class B3, role
  transition) share no literal template — their shape is the act
  itself — so they denominate structurally, by session. Members
  carry `run` (the run's id), `run_label` (the template rendered
  readable) and `run_slot` (the member's varying part, for the
  passage strip); the census is emitted as `runs`. The shell
  elapses members as passages at stops 0–3 (where a beat is both
  a procession member and a run member, the run governs), and at
  the Record every member presents priced as traffic — the floor's
  domain extended by shape: a run member shows a transmission of
  its run, not a story.
- Act-shape families (pair 16 — denomination route two; pair 18
  — generalized): the derivation denominates by shape at the
  coarsest grain true of every member. Where a family escapes
  the label template — one act performed in permuted clauses —
  route two denominates at the act's grain: (session, context,
  act-key). Pair 16 stated one act class (the answer act); pair
  18 derives the classes from the record's own verbs and
  references, under the weighing's disciplines — reference
  first, verb second, the tests conjunctive and face-bound. The
  act-key is extracted from the beat's own face: a GOVERNING
  REFERENCE (a governed object the label names — a question, a
  notice, a specification, a packet, a filing) joined to the
  ACT performed on it (the label's clerical verb governing that
  reference, with the event noun the verb moves where it gives
  one — an amendment entered, a settlement entered). A question
  carries its act with it: its disposition, in whatever
  completion verb the label gives (answered, discharged,
  closed), is the answer act. A nominal performance — the event
  noun and its reference, no verb spoken — keys to the verbal
  company of its (session, context, reference) whose members
  perform that event noun, where exactly one such company
  stands. A family is the whole company of its context
  performing the act, at least four members, differing only in
  seat and in the arrangement of the act's clauses; its stretch
  breaks at any distinguished beat that amends its governing
  reference (the joint amendment: over-merge misstates the
  record, under-merge merely leaves a run uncompressed). Route
  two considers only beats routes one and the processions left
  undenominated, and adopts the processions' correspondence
  exclusion (chases, verified-status notes, and main's own
  deliveries are correspondence, not performances);
  distinctions are never members. The census prints each
  family's derived key AND its delta — the members no stated
  class (pair 16's answer act) had caught — so the census
  eyeball weighs exactly the set of new claims. Members carry
  `family`, `family_label`, `family_slot`, `family_size` and
  `family_span_s`; the census is emitted as `families`.
- The Record's passage price (pair 18, Matter 2 — the price
  lever in its bounded form): at the Record (stop 4) a
  denominated member — of a procession, a run, or a family —
  still presents individually, whole and in order, but prices
  as a passage: the curve over its denomination's attested
  span, divided among the denomination's members at the Record
  (the same passage price as below the Record — the
  session-precision convention pricing an unattested span at
  the curve's maximum, as the processions price theirs), the
  floor skipped, the ceiling kept. Undenominated beats at the
  Record keep their prices whole. Every passage price is
  denominated on the artefact's face: each census entry
  (processions, runs, families) carries its Record passage —
  the span attested, the members counted, the shared price —
  and each member beat carries `record_price_s`. Completeness
  at the Record is a property of presence and order, not of
  dwell; the bar is the bar at every cut, and no exemption is
  carved.
- Recesses (the Author's direction, 2026-12-14 19:00 CST — the
  recess treatment): a beat whose attested window falls wholly
  inside a recess window of record (RECESS_WINDOWS below) is
  denominated `recess: true` and carries `recess_window`, the
  window's id; the windows themselves are emitted in the artefact
  as `recess_windows`, with their ruling and their working seats,
  so the shell composes the recess card from the artefact's data.
  A session-precision beat carries no attested instant and is
  never denominated. On the frozen 881 the denomination stood at
  zero by the record's own times (the frozen beats end at 13:19
  CST, before the window opens at 17:43 CST); the extended ledger
  (below) carries the recess's own course — the trigger-owning
  churches' work and the stand-downs inside the window — so the
  denomination now stands on the beats whose windows fall inside
  it. No beat is invented to fill a window.
- The extended ledger (pair 30, Act 1 — the Author's corrected
  denomination model, 2026-12-15 02:22 CST: "The closing only
  covers up to the final build. Everything between the start and
  the final build that gets approved has to be accounted for."):
  the post-freeze span is a stage of THIS build's derivation.
  The Relay's E4 derivation (build/recovery/
  e4-derivation-additions.json: 585 beats, s8-b5-188 → s8-b5-772,
  Session 8 stage 5 — the build-and-closing stage, mirroring
  Session 7's, per the frozen derivation report) is staged into
  the source and denominated inside the build by the standing
  routes (the Intentionalists' governing instrument:
  spirit-session8-continuation-denomination.md); the open tail
  is beaten on arrival (pair 30's weighing record, s8-b5-773;
  the final build's dispatch, s8-b5-774), and the span freezes
  at this build. The final build's own landing is NOT beaten:
  a derivation does not cite itself — it stands as the span's
  one open act, named in the artefact's e4_note, beaten by the
  Relay on arrival; the closing extension covers only what
  follows the final build. Tellings on this head read the
  extended ledger's count at the freeze, printed by the census
  below (the 888 of the earlier heads was the count of the
  ledger as then built).
- The span denominated at depth (pair 35 — pair 34's weighing,
  the rotation lot's build: the First Church leading, the
  Intentionalists building): the standing routes denominated
  the span thinly (three runs, thirteen beats), because their
  shapes were cut for the frozen spans' artefact-style labels
  and the span's beats carry message-style labels. Pair 32's
  pass found the cost: the Story broke inside the span, in the
  Build chapter, at the freeze restated five times standing
  ungrouped at the flat floor. This build denominates the span
  from the Intentionalists' census (graph/data/e4-census.json;
  filed as spirit-session8-e4-census.md under pair 34's
  weighing): the rounds as processions at the span's grain,
  the restatements as route-two families under the state-change
  guard, the template carriages as route-one runs, the
  distinctions standing at full weight — and no stretches: the
  census's eyeball found the span's register never runs
  unbroken at stretch scale, and the build prints the finding
  rather than manufacturing one. The census stage supersedes
  the standing routes over the span (their three runs are
  subsumed) and reconciles over the whole span: every derived
  beat accounted exactly once — denominated or standing at
  full weight; none lost, none merged out of existence, none
  counted twice — a disagreement named in the artefact's
  e4_census as a defect. The tail beaten at the final build
  (s8-b5-773, s8-b5-774) denominates with the span: the
  weighing record and the dispatch stand as distinctions.
  This build's own tail — pair 34's round and this build's
  dispatch and landing — is beaten on arrival by the Relay;
  a derivation does not cite itself.
"""
import re
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE / "data/ledger-source.json"
PARAMS = HERE / "data/curve-params.json"
E4_CENSUS_PATH = HERE / "data/e4-census.json"
TAIL_CENSUS_PATH = HERE / "data/tail-census.json"
CLOSING_CENSUS_PATH = HERE / "data/closing-census.json"
DUP_CENSUS_PATH = HERE / "data/duplicate-census.json"
# The closing record, as filed by the Holy Office and carried
# verbatim as this build's inputs (the closing build): the
# certification, the grievance rounds' outcome, and the closing
# loop's outcome. The closing sequence derives from these files —
# the derivation parses them at build time and fails loudly if a
# figure it requires is not there to be read.
CLOSING_RECORD_DIR = HERE / "data/closing-record"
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
S8_ROUNDS = {0: "The Pause", 1: "The Invitation Period", 2: "The Canonization",
             3: "The Work Set", 4: "The Distribution", 5: "The Build"}

# Beats the page's explanation layer leaves storyless (see the module
# docstring): the narration floor does not touch them. Verified EMPTY
# by the full narration scan of the built page at the telling's
# completion (HEAD 91f61d1) and re-verified on the floored build —
# every presented beat at grain 3 carries a story under the page's own
# truth test. Enter a beat here BY IDENTITY if a future scan names
# one storyless; never widen this set by rule.
STORYLESS = set()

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
    if sess == 8:
        return f"Session 8 · {S8_ROUNDS[stage]}"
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
    if b["cls"] == "B5":
        # Session 8 build staging rule (the Editors, as building desk):
        # a recovered transfer was admitted only on substance (the
        # recovery's own test), so it prices at the standard tenure;
        # the cut it enters is decided by grain_of, not by kind alone.
        return "standard"
    return "micro"

def grain_of(b):
    """The first depth stop at which the beat is presented (Session 8
    restatement, five stops, nested): 0 the Glance (monuments);
    1 the Families (+ stage beats); 2 the Story (+ the artefact
    record's standard beats and the record's interactions — the
    story with its conversations); 3 the Web (+ the artefact micro
    beats and the flow-carrying transfers — the house's web of
    exchanges); 4 the Record (+ every remaining transfer — the whole
    transcript)."""
    k = kind_of(b)
    if k == "monument":
        return 0
    if k == "stage":
        return 1
    if b["cls"] == "B5":
        if b["role"] == "interaction":
            return 2
        return 3 if b.get("flows") else 4
    if k == "standard":
        return 2
    return 3  # artefact micro enters at the Web

# --- processions (the build response, R1) ------------------------------------
# The record's roll-call rounds, denominated from the labels' own
# patterns. A family is a shape of act the council performs seat by
# seat in one sentence-shape; a round is one session-context company
# of a family, at least four members from at least four distinct
# seats. The seat is read from the label's head, under the seat's own
# names (the councils renamed their churches between sessions — the
# Parse Tree is the Structuralists, the Planted Beat the Beatists,
# the Audience the Receptionists, the Raw Note the Mystics, the
# Later Reading the Temporalists, the Final Cut the Editors).
SEAT_ALIASES = {
    "church of the letter": "letter", "the letter": "letter", "letter": "letter",
    "the relay": "relay", "relay": "relay",
    "intentionalists": "spirit", "the spirit": "spirit", "spirit": "spirit",
    "structuralists": "parse", "the structuralists": "parse",
    "the parse tree": "parse", "parse tree": "parse",
    "the temporalists": "later", "temporalists": "later",
    "the later reading": "later", "later reading": "later",
    "the beatists": "beat", "beatists": "beat",
    "the planted beat": "beat", "planted beat": "beat",
    "the receptionists": "audience", "receptionists": "audience",
    "the audience": "audience", "audience": "audience",
    "the mystics": "raw", "mystics": "raw",
    "the raw note": "raw", "raw note": "raw",
    "church of the final cut": "cut", "the final cut": "cut",
    "final cut": "cut", "the editors": "cut", "editors": "cut",
    "the first church": "first", "first church": "first",
}
SEAT_SURFACES = sorted(SEAT_ALIASES, key=len, reverse=True)

def seat_of(label):
    """(canonical seat, the surface as the label gives it, its span)
    read from the label's head; (None, None, None) where no seat is
    named there."""
    head, low = label[:64], label[:64].lower()
    best = None
    for s in SEAT_SURFACES:
        i = low.find(s)
        if i >= 0 and (best is None or i < best[0]
                       or (i == best[0] and len(s) > len(best[1]))):
            best = (i, s)
    if best is None:
        return None, None, None
    i, s = best
    return SEAT_ALIASES[s], label[i:i + len(s)], (i, i + len(s))

FAMILY_PATTERNS = {
    "interpretation": [
        r"files its (interpretation|creed|position paper)",
        r"files its Session \d+ rulings",
        r"files its position paper",
        r"\brules on\b",
        r"interpretation filed at",
        r"Session \d+ interpretation, (filed|delivered|re-filed)",
        r"['’]s? Session \d+ interpretation\b",
        r"['’]s? interpretation of\b",
        r"Session \d+ rulings on .*delivered",
    ],
    "crossover": [
        r"^Crossover — ",
        r"CROSSOVER (is )?filed",
        r"CROSSOVER FILED",
        r"crossover paper filed",
        r"['’]s? crossover\b.*\bfiled\b",
        r"['’]s? crossover filed",
        r"crossover (reviews|set) filed",
        r"crossover reviews (filed|delivered)",
    ],
    "discussion": [
        r"^Discussion — ",
        r"['’]s? discussion positions? filed",
        r"discussion positions filed",
        r"discussion paper filed",
        r"Session \d+ discussion filed at",
    ],
    "review": [
        r"points review is filed",
        r"points review filed at",
        r"POINTS REVIEW is filed",
    ],
    "ballot": [
        r"ballot is (filed|cast)",
        r"ballot filed at",
        r"ballot cast at",
        r"the vote is (cast|filed)",
        r"vote is filed at",
    ],
}
FAMILY_RES = {f: [re.compile(p, re.I) for p in ps]
              for f, ps in FAMILY_PATTERNS.items()}
FAMILY_DISPLAY = {"interpretation": "interpretations",
                  "crossover": "crossovers",
                  "discussion": "discussion positions",
                  "review": "points reviews",
                  "ballot": "ballots"}

def family_of(label):
    for f, res in FAMILY_RES.items():
        if any(r.search(label) for r in res):
            return f
    return None

def procession_distinguished(b):
    """A beat the record types with a distinction is never a
    procession member: an Author act or a canon event (class), a
    monument or a stage beat (kind), or a beat whose label
    denominates a schism, a correction, or a false start. Office
    chases, verified-status notes, and main's own deliveries are
    the rounds' correspondence, not their members."""
    if b["cls"] in ("B1", "B4"):
        return True
    if kind_of(b) in ("monument", "stage"):
        return True
    L = b["label"]
    if re.search(r"schism|correction|false start", L, re.I):
        return True
    return L.startswith("Main ") or "verified status" in L or "chase" in L

def denominate_processions(beats):
    """Denominate the rounds over the DERIVED order (the order the
    tour plays). Returns ({beat id: (round id, seat surface, round
    label)}, {round id: census entry}). A round's label is the
    members' shared template — their labels with the seat's name
    blanked — where one template covers at least half the company
    and at least four members, the slot filled by "each church";
    else the round's context and family name it."""
    from collections import Counter as _Counter
    groups = {}
    for b in beats:
        f = family_of(b["label"])
        if not f or procession_distinguished(b):
            continue
        canon, surface, span = seat_of(b["label"])
        if canon is None:
            continue
        key = (b["sess"], f, ctx_label(b))
        groups.setdefault(key, []).append(
            {"b": b, "seat": canon, "surface": surface, "span": span})
    per_beat, census = {}, {}
    for (sess, fam, ctx), ms in sorted(groups.items()):
        seats = {m["seat"] for m in ms}
        if len(ms) < 4 or len(seats) < 4:
            continue
        rid = f"proc-s{sess}-{fam}-{ms[0]['b']['stage']}"
        tmpls = _Counter()
        for m in ms:
            s, e = m["span"]
            tmpls[re.sub(r"\s+", " ",
                         m["b"]["label"][:s] + "·" + m["b"]["label"][e:]).strip()] += 1
        top, n = tmpls.most_common(1)[0]
        if n >= 4 and 2 * n >= len(ms):
            label = top.replace("·", "each church")
        else:
            label = f"{ctx} — the {FAMILY_DISPLAY[fam]} in procession"
        census[rid] = {"family": fam, "sess": sess, "ctx": ctx,
                       "members": len(ms), "seats": len(seats),
                       "label": label}
        for m in ms:
            per_beat[m["b"]["id"]] = (rid, m["surface"], label)
    return per_beat, census

# --- runs (pair 15 — the successor to R1) ------------------------------------
# The general mechanism beside the processions: compression
# denominated by SHAPE itself. A beat's label TEMPLATE slots its
# variable parts; a run is a chain of >=4 non-distinguished beats in
# one session sharing one template. The template's slots: seat names
# (the councils' own names from SEAT_ALIASES, plus the Office, the
# Street, the Author, and main — the desks as they appear), quoted
# spans, parentheticals (struck whole), file names, beat identifiers,
# issue references, section references' numbers, and numerals. A
# small set of clerical canonicalizations then unifies the record's
# receipt formulae — the correction-receipt verbs, the filed-state
# verbs, the custody-read formulae, the Question-7 discharge — each
# stated here, none widening beyond the formulae named.
RUN_SEAT_FORMS = sorted(set(SEAT_ALIASES) | {
    "the holy office", "holy office", "the office",
    "the street", "the author", "main"}, key=len, reverse=True)
RUN_SEAT_RE = re.compile(
    r"\b(" + "|".join(re.escape(s) for s in RUN_SEAT_FORMS) + r")\b(’s|'s)?",
    re.I)
RUN_MAX_GAP = 6        # intervening beats a chain link may span
RUN_MIN_SIZE = 4
RUN_SCHISM_IDS = {"s1-b2-021", "s7-b3-004"}   # the shell's SCHISMS
RUN_STAGE_KEY = "\x00stage-announcement"
RUN_GATE_KEY = "\x00gate-cycle"

# --- the gate cycle (pair 22 — the pair-19 Web sitting's locus) -------------
# Session 7's build chapter carries a gate re-run cycle: the gate
# re-run against each new HEAD in turn, its entries receipts of one
# seat (the Relay), so route two's company rule cannot reach it,
# and its labels vary in form, so no single template covers it.
# Like the stage announcements it denominates STRUCTURALLY — by a
# stated test over the beat's own face — under the same size rule.
# The test (Session 7, the build chapter's stage): a beat is a
# MEMBER where its label names a gate RUN without a standing-
# changing verdict — the gate's own re-run / re-read / check /
# entry named, a re-run dispatched, the gate re-running, a check
# re-run, or the gate's report delivered at the cycle's close. A
# beat is EXTRACTED — distinguished in effect, presenting
# individually at every stop, never a member — where its verdict
# CHANGES THE STANDING of what it judges: a PASS (a conformance
# that settles), defects struck, a finding confounded or upheld,
# a strike standing, a withdrawal, or a calibration that
# reproduced the specimen (a conformance that settles the
# instrument's standing). The extraction test runs first: a label
# carrying both a run and a verdict is the verdict's beat. The
# Intentionalists' rule, adopted by the weighing: a verdict
# extracts only where it changes standing — a re-run whose answer
# repeats the gate's standing state is a member. The cycle's
# differences are denominated on its census entry: the span of
# commits it covers (the HEADs named across members and extracted
# beats alike, in the record's order) and the verdict sequence
# (each extracted beat's verdict, denominated from its label by
# the stated trimming in gate_verdict_of).
GATE_MEMBER_RES = [
    re.compile(r"the gate's (whole |final )?(re-run|re-read|check[-\s]?\d|entry)\b", re.I),
    re.compile(r"at the gate\b[^—]{0,80}?\b(re-run|re-read|check|verification)\b", re.I),
    re.compile(r"the gate re-runs\b", re.I),
    re.compile(r"\bcheck \d+ has re-run\b", re.I),
    re.compile(r"\bre-run dispatched against\b", re.I),
    re.compile(r"\bgate report delivered\b", re.I),
]
# a standing-change marker: the verdict words, case-insensitive —
# and the PASS, which the record prints capitalized (an ordinary
# lowercase 'pass' — an execution pass, a pass stopped — is no
# verdict, and the test does not take it for one)
GATE_EXTRACT_RE = re.compile(
    r"\bstruck\b|\bconfounded\b|\bstanding\b|\bupheld\b"
    r"|\bwithdraw\w*\b|\breproduced\b|strike stands", re.I)
GATE_PASS_RE = re.compile(r"\bPASS\w*")
# the gate as the beat's SUBJECT: its possessive, its own verb, or
# an entry made at it. A verdict about other business that merely
# happens in the chapter — the Letter's strikes, the builder's
# landings, a reading stopped at the gate — is not the cycle's:
# the cycle's verdicts are the gate's own entries.
GATE_SUBJECT_RE = re.compile(
    r"the gate's\b|the gate (records|re-runs|runs|entered|delivers)\b"
    r"|entered at the gate\b", re.I)
GATE_HASH_RE = re.compile(r"\b[0-9a-f]{7}\b")

def gate_marker(text):
    """A standing-change marker stands in the text."""
    return bool(GATE_EXTRACT_RE.search(text) or
                GATE_PASS_RE.search(text))

def gate_test(b):
    """The gate cycle's test over one beat: 'extracted' where the
    GATE's own entry carries a verdict that changes standing,
    'member' where it names a gate run without one, else None.
    The cycle is Session 7's build chapter's — session 7, its
    closing stage."""
    if b["sess"] != 7 or b["stage"] != 5:
        return None
    L = b["label"]
    if gate_marker(L) and GATE_SUBJECT_RE.search(L):
        return "extracted"
    if any(rx.search(L) for rx in GATE_MEMBER_RES):
        return "member"
    return None

def gate_verdict_of(label):
    """An extracted beat's verdict, denominated from its label by
    a stated trimming: the seat head struck; clauses bounded by
    em-dashes, semicolons, and commas; the verdict is the first
    clause carrying a standing-change marker, plus each following
    clause that names neither the gate nor a run (the verdict's
    own continuation); a marker inside a parenthetical denominates
    by the parenthetical's content (the calibration's form)."""
    L = re.sub(r"^[A-Z][^:]{0,48}:\s*", "", label)
    clauses = [c.strip() for c in re.split(r"\s*—\s*|\s*;\s*|,\s*", L)
               if c.strip()]
    for n, c in enumerate(clauses):
        if not gate_marker(c):
            continue
        m = re.search(r"\(([^)]*(?:" + GATE_EXTRACT_RE.pattern +
                      r"|\bPASS\w*)[^)]*)\)", c, re.I)
        if m and not gate_marker(c[:m.start()]):
            return m.group(1)
        out = [c]
        for nxt in clauses[n + 1:]:
            if re.search(r"\bgate\b|\bre-run\b|\bre-read\b|\bcheck\b",
                         nxt, re.I):
                break
            out.append(nxt)
        return "; ".join(out)
    return None

def label_template(label):
    """The beat's label with its variable slots normalized: seat
    names to '·', every other variable span to '~'."""
    t = re.sub(r"“[^”]*”", " ~ ", label)
    t = re.sub(r'"[^"]*"', " ~ ", t)
    t = re.sub(r"\([^)]*\)", " ", t)
    t = RUN_SEAT_RE.sub("·", t)
    t = re.sub(r"[\w./-]+\.(md|py|json|html|txt|png)\b", " ~ ", t, flags=re.I)
    t = re.sub(r"\bs\d+-b\d+-\d+\b", " ~ ", t)
    t = re.sub(r"#\d+", " ~ ", t)
    t = re.sub(r"§[IVX0-9.]+", "§ ~", t)
    t = re.sub(r"\b\d+([:.]\d+)*\b", " ~ ", t)
    t = re.sub(r"[^a-z·~ ]", " ", t.lower())
    t = re.sub(r"\s+", " ", t).strip()
    # the clerical canonicalizations (stated in the section head)
    t = re.sub(r"\bexactly\b", "", t)
    t = re.sub(r"\b(the )?correction (is )?(received( and (entered|noted))?"
               r"|registered|entered|noted)\b", "correction received", t)
    t = re.sub(r"\bstands filed\b", "stands as filed", t)
    t = re.sub(r"\bstays filed\b", "stands as filed", t)
    t = re.sub(r"\b(the )?(custody settling|settling|custody) read\b",
               "the read", t)
    t = re.sub(r"\bthe custody settling\b", "the read", t)
    t = re.sub(r"\bquestion ~ discharges\b", "question ~ is answered", t)
    t = re.sub(r"\bquestion ~ answered\b", "question ~ is answered", t)
    t = re.sub(r"\bquestion ~ undertaking is discharged\b",
               "question ~ is answered", t)
    return re.sub(r"\s+", " ", t).strip()

def run_distinguished(b):
    """A beat the record types with a distinction is never a run
    member: an Author act (class B1), a monument, a schism-typed
    beat, or a correction-typed beat — the shell's acted shapes
    (false starts; withdrawals and replacements). Canonization-class
    is read as the adoption-typed monuments among the B4s, which the
    monument rule already holds out; a B4 event beat may be a
    member."""
    if b["cls"] == "B1":
        return True
    if kind_of(b) == "monument":
        return True
    if b["id"] in RUN_SCHISM_IDS:
        return True
    L = b["label"]
    if re.search(r"false start", L, re.I):
        return True
    return bool(re.search(r"withdraws|withdrawn|replaces|"
                          r"does not stand|vacated", L, re.I))

def run_slot_of(b):
    """The member's varying part, for the passage strip: its seat's
    name where the label names one; else its quoted span (a build's
    title, a question's text); else its label's head."""
    canon, surface, span = seat_of(b["label"])
    if surface:
        return surface
    m = re.search(r"“([^”]+)”", b["label"])
    if m:
        return m.group(1)
    return re.split(r"\s—\s|:\s", b["label"], maxsplit=1)[0]

def run_display_label(tmpl):
    """The template rendered readable for the framing card: the
    first seat slot — the run's actor — reads 'each church'; later
    seat slots and every other slot elide to an ellipsis, so the
    denomination never names a recipient the template slotted."""
    s = tmpl.replace("~", "…")
    if "·" in s:
        head, _, tail = s.partition("·")
        s = head + "each church" + tail.replace("·", "…")
    s = re.sub(r"\s+", " ", s).strip()
    if s.startswith("each church "):
        s = "Each church — " + s[len("each church "):]
    elif s:
        s = s[:1].upper() + s[1:]
    return s

def denominate_runs(beats, wins):
    """Denominate the runs over the DERIVED order. Returns
    ({beat id: (run id, run label, run slot, run size, span_s)},
    {run id: census entry}). Stage announcements (class B3, role
    transition) share no literal template — their labels name the
    round, never the shape — so they denominate structurally, by
    session, under the same size rule; the gate cycle (pair 22)
    denominates structurally the same way, by its stated test,
    its standing-changing verdicts extracted before any grouping;
    every other run denominates by label template. Chains link
    members separated by at most RUN_MAX_GAP intervening beats,
    so distinguished beats inside a run's span present
    individually and the run spans them."""
    groups = {}
    for i, b in enumerate(beats):
        if run_distinguished(b):
            continue
        if b["cls"] == "B3" and b["role"] == "transition":
            key = (b["sess"], RUN_STAGE_KEY)
        elif gate_test(b) == "member":
            # the gate cycle denominates structurally, like the
            # stage announcements: its members key to the cycle,
            # never to their varying label forms; its extracted
            # verdicts are not candidates at all — they present
            # individually, as the distinguished do
            key = (b["sess"], RUN_GATE_KEY)
        else:
            tmpl = label_template(b["label"])
            if len([w for w in tmpl.split() if re.search(r"[a-z]", w)]) < 2:
                continue
            key = (b["sess"], tmpl)
        groups.setdefault(key, []).append(i)
    chains = []
    for (sess, tmpl), idxs in groups.items():
        if tmpl in (RUN_STAGE_KEY, RUN_GATE_KEY):
            if len(idxs) >= RUN_MIN_SIZE:
                chains.append((sess, tmpl, idxs))
            continue
        cur = [idxs[0]]
        for a, c in zip(idxs, idxs[1:]):
            if c - a - 1 <= RUN_MAX_GAP:
                cur.append(c)
            else:
                chains.append((sess, tmpl, cur))
                cur = [c]
        chains.append((sess, tmpl, cur))
    chains = [c for c in chains if len(c[2]) >= RUN_MIN_SIZE]
    chains.sort(key=lambda c: c[2][0])
    per_beat, census = {}, {}
    for n, (sess, tmpl, idxs) in enumerate(chains, 1):
        rid = f"run-{n:02d}"
        if tmpl == RUN_STAGE_KEY:
            label = f"The stage announcements of Session {sess}"
            tmpl_out = "stage announcement"
        elif tmpl == RUN_GATE_KEY:
            label = "The gate's re-run cycle — Session 7's build chapter"
            tmpl_out = "gate cycle"
        else:
            label = run_display_label(tmpl)
            tmpl_out = tmpl
        w0, w1 = wins[idxs[0]], wins[idxs[-1]]
        span_s = None
        if w0 is not None and w1 is not None:
            span_s = round(max(0.0, (w1[1] - w0[0]).total_seconds()), 1)
        census[rid] = {"sess": sess, "template": tmpl_out, "label": label,
                       "members": len(idxs),
                       "first": beats[idxs[0]]["id"],
                       "last": beats[idxs[-1]]["id"], "span_s": span_s}
        if tmpl == RUN_GATE_KEY:
            # the cycle's differences, denominated on its face:
            # the span of commits it covers — the HEADs named
            # across its members and its extracted verdicts alike,
            # in the record's order — and the verdict sequence,
            # each extracted beat with its verdict denominated
            commits, verdicts = [], []
            for j, bj in enumerate(beats):
                gt = gate_test(bj)
                if gt is None:
                    continue
                for h in GATE_HASH_RE.findall(bj["label"]):
                    if h not in commits:
                        commits.append(h)
                if gt == "extracted":
                    verdicts.append({"beat": bj["id"],
                                     "verdict": gate_verdict_of(bj["label"])})
            census[rid]["gate"] = {"commits": commits,
                                   "extracted": verdicts}
        for i in idxs:
            per_beat[beats[i]["id"]] = (rid, label, run_slot_of(beats[i]),
                                        len(idxs), span_s)
    return per_beat, census

# --- the stretch (pair 26 — the penumbra, denominated as experienced) -------
# Pair 24's second finding: the gate cycle's denomination drew the
# cycle at the gate's own entries, and the stretch still read to
# fresh eyes as one unbroken cycle of re-runs, because its PENUMBRA
# was never the denomination's object — the extracted verdicts
# standing individually, the isolated members, and the gate-adjacent
# register around them in the same sentence-shape (G-9 held,
# released, corrected, and abolished between the cycle's members;
# run filings and correction entries in the same form). A reader
# experiences a register, wider than any run inside it. The
# denomination's object at the deep cuts is therefore the STRETCH:
# the maximal run of one chapter's clerical register between story
# events, denominated whole under its own key.
#
# The chapter is Session 7's Build (session 7, stage 5 — the gate
# cycle's own stage). A STORY EVENT bounds a clerical run and stands
# outside every stretch: a monument (the record's own story grain —
# an arbitration transition, a canonization adoption, an Author
# verdict) or an Author act (class B1). The clerical runs are the
# maximal spans of the chapter's own sequence (its beats in derived
# order) containing no story event; THE GATE STRETCH is the run the
# gate cycle stands in (the run holding a gate-cycle member). A
# stretch whose members included a story event would be over-merged
# by construction; the bound makes that impossible here, and the
# census below is eyeballed for it regardless.
#
# Inside the stretch, DISTINCTIONS stand as its events, at full
# weight and full price — never members, never passaged: the gate
# cycle's extracted verdicts (gate_test's 'extracted' — a verdict
# that changed standing), and the correction-typed beats
# (run_distinguished's acted shapes: withdrawals, replacements,
# false starts, vacated standings). Every other beat of the run is
# a MEMBER. Adjacency is a presentation fact, never a membership
# claim: a member is a member wherever it stands in the order, and
# no member is thereby declared a member of the cycle, a run, or a
# family it does not already belong to.
#
# The stretch's two registers (the pair-26 weighing): at the Web it
# takes the composite treatment — its members present in
# chapter-scale passage-frames under pair 22's bounds and pair 26's
# step law, its events standing individually inside its span; at
# the Record it takes PRICE ONLY — every member prices at the
# stretch's passage rate (pair 18's lever applied to the stretch
# denomination: the curve over the stretch's attested span divided
# among its members), the floor skipped, the ceiling kept, and
# presentation stays beat by beat, whole, in order. Where a beat
# holds both a stretch membership and a run/family/procession
# membership, the STRETCH governs its Record price: it is the
# widest denomination, and the one this round adds. The stretch's
# face denominates its span, its count, and its contents' shape:
# the span of commits it covers (the HEADs named across its span,
# members and events alike, in the record's order) and the verdict
# sequence its extracted events gathered.
STRETCH_LABEL = "The gate chapter's clerical stretch — Session 7 · The Build"

def stretch_story_event(b):
    """A story event, by the record's own typing: a monument-kind
    beat (an arbitration, an adoption, an Author verdict) or an
    Author act (class B1)."""
    return kind_of(b) == "monument" or b["cls"] == "B1"

def denominate_stretch(beats, wins):
    """Denominate the gate chapter's clerical stretch whole.
    Returns ({beat id: (stretch id, stretch label)},
    {beat id: stretch id} for its events, {stretch id: census})."""
    chap = [i for i, b in enumerate(beats)
            if b["sess"] == 7 and b["stage"] == 5]
    runs, cur = [], []
    for i in chap:
        if stretch_story_event(beats[i]):
            if cur:
                runs.append(cur)
                cur = []
        else:
            cur.append(i)
    if cur:
        runs.append(cur)
    target = None
    for r in runs:
        if any(gate_test(beats[i]) == "member" for i in r):
            target = r
            break
    if target is None:
        return {}, {}, {}
    sid = "stretch-01"
    members, events = [], []
    for i in target:
        b = beats[i]
        if gate_test(b) == "extracted" or run_distinguished(b):
            events.append(i)
        else:
            members.append(i)
    w0, w1 = wins[members[0]], wins[members[-1]]
    span_s = None
    if w0 is not None and w1 is not None:
        span_s = round(max(0.0, (w1[1] - w0[0]).total_seconds()), 1)
    commits, verdicts, ev_entries = [], [], []
    for i in target:
        b = beats[i]
        for h in GATE_HASH_RE.findall(b["label"]):
            if h not in commits:
                commits.append(h)
        if gate_test(b) == "extracted":
            v = gate_verdict_of(b["label"])
            verdicts.append({"beat": b["id"], "verdict": v})
            ev_entries.append({"beat": b["id"], "kind": "verdict",
                               "verdict": v})
        elif run_distinguished(b):
            ev_entries.append({"beat": b["id"], "kind": "correction",
                               "verdict": None})
    census = {sid: {"sess": 7, "label": STRETCH_LABEL,
                    "members": len(members), "events": ev_entries,
                    "first": beats[target[0]]["id"],
                    "last": beats[target[-1]]["id"],
                    "span_s": span_s,
                    "gate": {"commits": commits,
                             "extracted": verdicts}}}
    per_member = {beats[i]["id"]: (sid, STRETCH_LABEL) for i in members}
    per_event = {beats[i]["id"]: sid for i in events}
    return per_member, per_event, census

# --- act-shape families (pair 16 — denomination route two; pair 18 — generalized)
# The grain rule (pair 16, weighed): the derivation denominates by
# shape at the COARSEST grain true of every member. Route one (the
# runs) denominates at the label template's grain; where a family
# escapes the template — its members performing one act in permuted
# clauses, so no single word-order covers them — route two
# denominates at the act's grain. Pair 16 stated one act class (the
# answer act); pair 18 GENERALIZES the extraction under the pair-18
# weighing's disciplines: the act classes are derived from the
# record's own verbs and references, not stated one by one —
# reference first, verb second, the tests conjunctive and
# face-bound, the derivation printing its claims (each family's
# derived key and its DELTA against the stated class) so the census
# eyeball weighs exactly the set of new claims.
#
# THE EXTRACTION, as stated. A beat's label is read clause by
# clause (parentheticals and quoted spans struck, as the templates
# strike them; clauses bounded by em-dashes, semicolons, colons).
# In a clause, a GOVERNING REFERENCE is a noun phrase headed by a
# governed-object noun (FAM_HEADS: a question, a notice, a
# specification, a packet, a filing — the record's instruments),
# in its stated surface forms: 'Question N' named outright, the
# ordinal form ('the seventh answer' names Question 7), a
# determiner phrase ('the Office's defect notice', 'the instrument
# specification'), or the possessor of a part phrase ('the
# specification's pacing model' keys the specification — an act on
# a named part of a governed object is an act on the object; where
# the possessed noun is itself a clerical event — a re-run, a
# direction — the phrase keys nothing). A phrase's owner is dropped
# where the owner is a seat (the company's members own their
# phrases severally); descriptive modifiers (FAM_DESCRIPTIVE — the
# held specification, the corrected summons) are not part of a
# reference's identity. The ACT is the clause's clerical verb
# (FAM_VERB_FORMS — the record's completion verbs, in verb position
# only: a form standing as an adjective inside a noun phrase, 'the
# settled text', is no verb) that GOVERNS the reference — the
# reference standing as its subject, its direct object, or its
# governed phrase — joined to the EVENT NOUN the verb moves where
# the clause gives one as its subject or object (an amendment
# entered, a settlement entered). A question carries its act with
# it: any completion verb governing a question denominates the
# ANSWER act (pair 16's stated class, generalized: the reference
# determines the act). A NOMINAL performance — a clause leading
# with an event noun governing a reference, no verb spoken ('A
# further amendment to the instrument specification, ... routed
# to the gate') — keys to the verbal company of its (session,
# context, reference) whose members perform that event noun,
# where exactly one such company stands; a nominal company with
# no verbal company denominates under its event noun alone if it
# reaches the size.
#
# A family is a COMPANY — the round form: its members differ in
# seat. A single seat's repeated receipts, differing in their
# objects, are a series, not a round, and denominate nothing
# under route two (the eyeball's standing test, stated here so
# the census can be audited against it).
# COMPANY RESOLUTION, as stated. Candidate pairs group by
# (session, context, act, reference head). Within a head-group the
# reference's forms resolve within their owner: an owner's
# unmodified forms attach to its one modified form (the short
# form names the owner's object — 'the Office's notice'; the
# fuller form names which — 'the Office's defect notice'); where
# two modified forms of one owner compete (the instrument
# specification against the ledger specification, under no
# owner), the group splits by form and the unmarked forms attach
# to none — a reference is not guessed. A resolved company
# whose reference is an owner alone ('answering the Office') merges
# into the company of the same (session, context, act) whose
# reference that owner owns, where exactly one stands — the short
# form names the owner in its governing capacity, and the fuller
# forms in its own company name what it governs. A beat keying to
# several companies joins one: companies claim in order of size,
# then of first standing, and a beat already claimed is not
# claimed again. THE AMENDMENT-BREAK RULE (the joint amendment)
# rides unchanged: a family's stretch breaks at any distinguished
# beat that amends its governing reference — a distinguished beat
# (route one's set) whose label names the reference or its
# governing frame; before an amendment one act, after it a
# second, denominated separately if it too reaches the size.
# Over-merge misstates the record; under-merge merely leaves a
# run uncompressed — the break is the bound the extraction can
# actually perform. Route two considers only beats routes one and
# the processions left undenominated; it adopts the processions'
# correspondence exclusion (a label denominating a chase, a
# verified-status note, or one of main's own deliveries is
# correspondence, not a performance); distinctions are never
# members, exactly as in route one. A family denominates,
# passages, and prices exactly as a template run does — and at
# the Record, as a passage (the pair-18 price lever, in main).
FAM_MIN_SIZE = 4
FAM_ORDINALS = {"first": 1, "second": 2, "third": 3, "fourth": 4,
                "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8,
                "ninth": 9, "tenth": 10}
# pair 16's stated tests, kept whole — they denominate nothing now;
# they are the DELTA's baseline (the stated class against which
# each generalized family's new members are counted)
FAM_ACT_RE = re.compile(
    r"\banswers?\b|\banswered\b|\bdischarges?\b|\bdischarged\b"
    r"|\bcloses\b[^.]*\banswer\b", re.I)
# the answer act's governing frame: the text the act answers on —
# the words an amendment of that text would carry. The discharge
# act (pair 22) is the same act in its receipt form and answers
# on the same text, so its governing frame is the answer's.
FAM_FRAMES = {"answer": ("settled text", "settling read", "§IX"),
              "discharge": ("settled text", "settling read", "§IX")}
FAM_LABELS = {"answer": "Each church answers {ref} on the settled text",
              "discharge": "Each church discharges {ref} on the settled text"}

def pair16_reference(label):
    """Pair 16's governing reference, in its stated surface forms:
    'Question N' named outright, or the ordinal form — 'the seventh
    answer' names Question 7 of the session's question series."""
    m = re.search(r"\bQuestion\s+(\d+)\b", label, re.I)
    if m:
        return "Question " + m.group(1)
    m = re.search(r"\b(" + "|".join(FAM_ORDINALS) + r")\s+answer\b",
                  label, re.I)
    if m:
        return "Question " + str(FAM_ORDINALS[m.group(1).lower()])
    return None

def pair16_act_key(b):
    """Pair 16's act-key — (governing reference, act class) — or
    None: the one stated class, the answer act, extracted by its two
    tests. Kept as the delta's baseline."""
    ref = pair16_reference(b["label"])
    if ref is None or not FAM_ACT_RE.search(b["label"]):
        return None
    return (ref, "answer")

# the generalized extraction's stated vocabularies: the record's
# clerical completion verbs (verb forms only — the bare noun
# 'answer'/'filing' is no verb), its governed-object heads, its
# clerical event nouns, and its descriptive modifiers
FAM_VERB_FORMS = {
    "answer": r"answers|answered|answering",
    "discharge": r"discharges|discharged|discharging",
    "close": r"closes|closed|closing",
    "enter": r"enters|entered|entering",
    "receive": r"receives|received|receiving",
    "file": r"files|filed",
    "announce": r"announces|announced|announcing",
    "deliver": r"delivers|delivered|delivering",
    "record": r"records|recorded|recording",
    "amend": r"amends|amended|amending",
    "settle": r"settles|settled|settling",
    "carry": r"carries|carried|carrying",
    "issue": r"issues|issued|issuing",
    "correct": r"corrects|corrected|correcting",
    "hold": r"holds|held|holding",
    "depart": r"departs|departed|departing",
    "adopt": r"adopts|adopted|adopting",
    "cast": r"casts|cast|casting",
}
FAM_VERB_RES = {s: re.compile(r"(?:" + f + r")\Z", re.I)
                for s, f in FAM_VERB_FORMS.items()}
FAM_HEADS = {"question", "notice", "specification", "summons", "packet",
             "filing", "draft", "addendum", "text", "plan", "paper",
             "review", "ballot", "ledger", "canon", "book", "procedure",
             "layout", "office", "gate", "tally", "collation"}
FAM_EVENT_NOUNS = {"amendment", "settlement", "disposition", "release",
                   "correction", "abolition", "call", "filing", "delivery",
                   "verdict", "ruling", "direction", "answer", "chase",
                   "run", "re-run", "re-read", "check"}
FAM_DESCRIPTIVE = {"held", "settled", "settling", "corrected", "amended",
                   "combined", "standing", "own", "crossed",
                   "re-issued", "re-filed"}
FAM_PAST = {"answer": "answered", "discharge": "discharged",
            "close": "closed", "enter": "entered", "receive": "received",
            "file": "filed", "announce": "announced",
            "deliver": "delivered", "record": "recorded",
            "amend": "amended", "settle": "settled", "carry": "carried",
            "issue": "issued", "correct": "corrected", "hold": "held",
            "depart": "departed", "adopt": "adopted", "cast": "cast"}
FAM_GERUND = {"answer": "Answering", "discharge": "Discharging",
              "close": "Closing", "enter": "Entering",
              "receive": "Receiving", "file": "Filing",
              "announce": "Announcing", "deliver": "Delivering",
              "record": "Recording", "amend": "Amending",
              "settle": "Settling", "carry": "Carrying",
              "issue": "Issuing", "correct": "Correcting",
              "hold": "Holding", "depart": "Departing",
              "adopt": "Adopting", "cast": "Casting"}
FAM_DETERMINERS = {"the", "a", "an", "its", "their", "his", "her",
                   "this", "that", "our", "your"}
FAM_PREPOSITIONS = {"in", "to", "on", "under", "at", "for", "of",
                    "against", "into", "upon", "by"}

def _fam_singular(w):
    w = w.lower()
    if w.endswith("ies") and len(w) > 3:
        return w[:-3] + "y"
    if w.endswith("s") and not w.endswith("ss") and len(w) > 2:
        return w[:-1]
    return w

def _fam_tokens(text):
    return [(m.group(0), m.start(), m.end())
            for m in re.finditer(r"[A-Za-zÀ-ÿ'’-]+|\d+", text)]

def _fam_clean(label):
    """The label with parentheticals and quoted spans struck, as
    the templates strike them — subordinate matter denominates
    nothing."""
    t = re.sub(r"\([^)]*\)", " ", label)
    t = re.sub(r"“[^”]*”", " ", t)
    t = re.sub(r'"[^"]*"', " ", t)
    return t

def _fam_is_seat(surface):
    return seat_of(surface)[0] is not None

def fam_ref_phrases(segment):
    """The governing-reference phrases in one clause segment. Each
    is a dict: head (the governed object's noun, singular), owner
    (the phrase's possessive owner, seats dropped, or None),
    modifier (the distinguishing noun-adjunct, or None),
    descriptive (True where only descriptive modifiers stand),
    part (True where keyed through a part phrase), form (the
    canonical display, owner/modifier/head), key (the canonical
    identity: (owner, modifier, head) with descriptive matter
    struck), span (the phrase's span in the segment)."""
    toks = _fam_tokens(segment)
    words = [t[0] for t in toks]
    lows = [w.lower() for w in words]
    out = []
    # 'Question N' named outright, and the ordinal form
    for m in re.finditer(r"\bQuestion\s+(\d+)\b", segment, re.I):
        out.append({"head": "question", "owner": None, "modifier": None,
                    "descriptive": False, "part": False,
                    "form": "Question " + m.group(1),
                    "key": ("", "", "question " + m.group(1)),
                    "span": m.span()})
    for m in re.finditer(r"\b(" + "|".join(FAM_ORDINALS) +
                         r")\s+answer\b", segment, re.I):
        n = FAM_ORDINALS[m.group(1).lower()]
        out.append({"head": "question", "owner": None, "modifier": None,
                    "descriptive": False, "part": False,
                    "form": "Question " + str(n),
                    "key": ("", "", "question " + str(n)),
                    "span": m.span()})
    for j, (w, s0, s1) in enumerate(toks):
        head = _fam_singular(w)
        if head not in FAM_HEADS or head == "question":
            continue
        # look back over the phrase: modifiers, then an owner, then
        # a determiner — at most five tokens, stopping at a verb, a
        # preposition, or another head
        owner, modifier, descriptive = None, None, False
        mods = []
        k = j - 1
        while k >= 0 and j - k <= 5:
            lw = lows[k]
            if lw.endswith("'s") or lw.endswith("’s") or lw.endswith("'"):
                # the possessive token: the owner is it and any
                # capitalized or lowercase adjunct before it
                w0 = words[k]
                if w0.endswith("'s") or w0.endswith("’s"):
                    w0 = w0[:-2]
                elif w0.endswith("'"):
                    w0 = w0[:-1]
                own = [w0]
                k2 = k - 1
                while k2 >= 0 and (words[k2][0].isupper() or
                                   lows[k2] in ("holy", "screening")):
                    own.insert(0, words[k2])
                    k2 -= 1
                owner = " ".join(own)
                k = k2
                break
            if lw in FAM_DETERMINERS or lw == "and":
                k -= 1
                break
            if lw in FAM_PREPOSITIONS or _fam_singular(lw) in FAM_HEADS:
                break
            if any(rx.fullmatch(lw) for rx in FAM_VERB_RES.values()):
                break
            if lw in FAM_DESCRIPTIVE:
                descriptive = True
            elif re.match(r"^[a-zà-ÿ'’-]+$|^\d+$", lw):
                mods.insert(0, words[k])
            k -= 1
        if mods:
            modifier = " ".join(mods)
        if owner and _fam_is_seat(owner):
            owner = None
        parts = []
        if owner:
            parts.append(owner + "'s")
        if modifier:
            parts.append(modifier)
        parts.append(head)
        out.append({"head": head, "owner": owner, "modifier": modifier,
                    "descriptive": descriptive, "part": False,
                    "form": " ".join(parts),
                    "key": (owner.lower() if owner else "",
                            modifier.lower() if modifier else "", head),
                    "span": (s0, s1)})
    # part phrases: "X's Y" where Y is no governed object and no
    # clerical event — the act on the part keys the whole (X)
    for m in re.finditer(r"([A-Za-z'’-]+)'s\s+([A-Za-z'’-]+)\s+([A-Za-z'’-]+)",
                         segment, re.I):
        x = _fam_singular(m.group(1))
        y = _fam_singular(m.group(3))
        if x in FAM_HEADS and y not in FAM_HEADS and \
                y not in FAM_EVENT_NOUNS:
            out.append({"head": x, "owner": None, "modifier": None,
                        "descriptive": False, "part": True,
                        "form": x, "key": ("", "", x), "span": m.span()})
    return out

def fam_verbs(segment):
    """The clause's clerical verbs in verb position: (stem, span).
    A form standing as an adjective inside a noun phrase — preceded
    by a determiner and followed by a noun ('the settled text',
    'the held specification', 'the closing verification') — is no
    verb and denominates nothing."""
    toks = _fam_tokens(segment)
    words = [t[0] for t in toks]
    lows = [w.lower() for w in words]
    out = []
    for idx, (w, s0, s1) in enumerate(toks):
        lw = w.lower()
        stem = None
        for st, rx in FAM_VERB_RES.items():
            if rx.fullmatch(lw):
                stem = st
                break
        if stem is None:
            continue
        prev = lows[idx - 1] if idx > 0 else ""
        nxt = lows[idx + 1] if idx + 1 < len(words) else ""
        if prev in FAM_DETERMINERS and nxt and \
                not any(rx.fullmatch(nxt) for rx in FAM_VERB_RES.values()) and \
                nxt not in FAM_PREPOSITIONS and \
                nxt not in ("is", "are", "was", "were", "be", "been",
                            "and", "or"):
            continue  # adjective position inside a noun phrase
        out.append((stem, (s0, s1)))
    return out

def _fam_governed_ref(verb_span, refs, segment):
    """The reference a verb governs: a reference standing as its
    subject (the nearest phrase ending before it), else as its
    direct object (the nearest phrase opening after it with no
    preposition between), else as its governed phrase (the nearest
    phrase after it). Returns (phrase, relation) or (None, None)."""
    before = [r for r in refs if r["span"][1] <= verb_span[0]]
    after = [r for r in refs if r["span"][0] >= verb_span[1]]
    if before:
        return max(before, key=lambda r: r["span"][1]), "subject"
    for r in sorted(after, key=lambda r: r["span"][0]):
        between = segment[verb_span[1]:r["span"][0]].strip(" ,")
        if not between or \
                not any(t[0].lower() in FAM_PREPOSITIONS
                        for t in _fam_tokens(between)):
            return r, "object"
        return r, "governed"
    return None, None

def _fam_subject_event(segment, verb_span):
    """The event noun a verb moves, standing as its clause's
    subject: the last event-noun token before the verb that is not
    inside a reference phrase ('amendment entered', 'the three
    settlements are entered')."""
    best = None
    for w, s0, s1 in _fam_tokens(segment):
        if s1 <= verb_span[0] and _fam_singular(w) in FAM_EVENT_NOUNS:
            best = _fam_singular(w)
    return best

def fam_discharge(text):
    """THE DISCHARGE TEST (pair 22 — the pair-19 Record sitting's
    locus, weighed in session8-pair22-weighing-record.md §III): a
    question performance is a DISCHARGE — the act in its receipt
    form, the completed answer handed back and closed — where the
    performance's own face carries one of three marks, each stated
    and face-bound: (D1) a discharge verb stands in the label, or
    'closes' governs an answer ('Question 7 discharges'; 'this
    seat's Question 7 undertaking is discharged'; 'the settling
    read closes our crossover's seventh answer'); (D2) the custody
    or settling read stands RECEIVED ('custody read received',
    'the settling read is received', 'the custody settling read
    is received') — the receipt of the read whose arrival closes
    the question; (D3) the standing clause rides the label
    ('nothing in … moves') — the family's own membership test in
    its members' own words (the Intentionalists' standing clause,
    adopted by the weighing as the act's test): the performance
    states that nothing moves, which is the discharge's content.
    A performance carrying none of the three is the ANSWER act
    itself. The test runs over the whole performance, not one
    clause: a receipt's marks stand in its neighbouring clauses
    (the read received in one, the question answered in the
    next), and the act is the performance's, not a clause's."""
    low = text.lower()
    if re.search(r"\bdischarg\w*\b", low):
        return True
    if re.search(r"\bcloses\b[^.;—]*\banswer\b", low):
        return True
    if re.search(r"\b(?:custody|settling)\b[^.;—]*\bread\b"
                 r"[^.;—]*\breceived\b", low):
        return True
    if re.search(r"\bnothing in\b[^.;—]*\bmoves\b", low):
        return True
    return False

def fam_act_pairs(b):
    """The beat's candidate (act, reference) pairs under the
    generalized extraction. An act is (event noun or None, verb
    stem or None); a question reference denominates the answer act
    whatever its completion verb — unless the performance carries
    the discharge test's marks, where it denominates the DISCHARGE
    act, the answer in its receipt form (pair 22). A nominal
    performance — a clause leading with an event noun governing
    a reference, no verb in the clause performing on it — yields
    its (event noun, None) pair for the company merge."""
    text = _fam_clean(b["label"])
    segments = [s for s in re.split(r"\s*[—;:]\s*", text) if s.strip()]
    pairs = []
    for seg in segments:
        refs = fam_ref_phrases(seg)
        if not refs:
            continue
        verbs = fam_verbs(seg)
        seg_pairs = []
        for stem, vspan in verbs:
            ref, _rel = _fam_governed_ref(vspan, refs, seg)
            if ref is None:
                continue
            ev = _fam_subject_event(seg, vspan)
            if ref["head"] == "question":
                seg_pairs.append(((None, "discharge"
                                   if fam_discharge(text) else "answer"),
                                  ref))
            else:
                seg_pairs.append(((ev, stem), ref))
        if seg_pairs:
            pairs.extend(seg_pairs)
            continue
        # the nominal form: the clause's first noun phrase is an
        # event noun governing a reference in the same clause
        toks = _fam_tokens(seg)
        lead = None
        for w, s0, s1 in toks[:6]:
            if _fam_singular(w) in FAM_EVENT_NOUNS:
                lead = _fam_singular(w)
                break
            if _fam_singular(w) in FAM_HEADS:
                break
        if lead is not None:
            ref = min(refs, key=lambda r: r["span"][0])
            pairs.append(((lead, None), ref))
    # one pair per (act, reference key): the verbal form of an act
    # outranks its nominal form for the same reference
    best = {}
    for act, ref in pairs:
        k = (act, ref["key"])
        if k not in best:
            best[k] = (act, ref)
    return list(best.values())

def fam_act_display(act):
    """The act denominated in plain words, for the census: the
    answer act by its name; an event-noun act as 'amendment
    entered'; a bare verb by its stem."""
    ev, stem = act
    if stem in ("answer", "discharge") and ev is None:
        return stem
    if ev and stem:
        return f"{ev} {FAM_PAST[stem]}"
    if ev:
        return ev
    return stem

def fam_label_for(act, ref, members, beats):
    """The family's denomination, composed from its key: the
    question form as pair 16 printed it; an event-noun act as the
    act named with its reference ('Amendment entered in the
    instrument specification', the preposition the members' own);
    a bare verb as its gerund with the reference ('Answering the
    Office's defect notice')."""
    ev, stem = act
    if ref["head"] == "question":
        return FAM_LABELS[stem if stem in FAM_LABELS else "answer"] \
            .format(ref=ref["form"])
    disp = "the " + ref["form"] if ref["head"] != "question" else ref["form"]
    if ev and stem:
        preps = {}
        for i in members:
            m = re.search(r"\b(in|to|on|under|at)\s+the\s+"
                          r"(?:[a-zà-ÿ'’-]+\s+){0,2}" +
                          re.escape(ref["head"]) + r"\b",
                          beats[i]["label"], re.I)
            if m:
                preps[m.group(1).lower()] = preps.get(m.group(1).lower(), 0) + 1
        prep = max(preps, key=preps.get) if preps else "in"
        return f"{ev.capitalize()} {FAM_PAST[stem]} {prep} {disp}"
    if ev:
        return f"{ev.capitalize()} — {disp}"
    return f"{FAM_GERUND[stem]} {disp}"

def fam_amender(b, ref, act):
    """A distinguished beat amending a family's governing
    reference: distinguished in route one's sense, and its label
    names the reference (its owner and head, its modifier and
    head, or the reference outright) or the reference's governing
    frame. The test is one the extraction can perform —
    amendments stand in the distinguished set already; content is
    never guessed."""
    if not run_distinguished(b):
        return False
    L = b["label"]
    if ref["head"] == "question":
        if re.search(r"\b" + re.escape(ref["form"]) + r"\b", L, re.I):
            return True
        return any(f in L for f in FAM_FRAMES.get(act[1],
                                                  FAM_FRAMES["answer"]))
    low = L.lower()
    if ref["head"] not in low:
        return False
    if ref["owner"] and ref["owner"].lower() not in low:
        return False
    if ref["modifier"] and ref["modifier"].lower() not in low:
        return False
    return True

def fam_correspondence(b):
    """The processions' correspondence exclusion, adopted: a label
    denominating a chase, a verified-status note, or one of main's
    own deliveries is the rounds' correspondence, not a
    performance."""
    L = b["label"]
    return "chase" in L or "verified status" in L or L.startswith("Main ")

def denominate_families(beats, wins, taken):
    """Denominate the act-shape families over the DERIVED order,
    under the generalized extraction. `taken` holds the ids routes
    one and the processions already denominated — route two
    considers only the rest. Returns ({beat id: (family id, family
    label, family slot, family size, span_s)}, {family id: census
    entry}). Companies resolve their reference forms, merge their
    nominal and owner-short forms, claim their beats in order of
    size then of first standing, and split at any amender standing
    between members (the amendment-break rule); each part
    denominates separately if it reaches the size. Each census
    entry carries the family's DELTA — its members pair 16's
    stated class did not catch, by identity."""
    cand = {}
    for i, b in enumerate(beats):
        if b["id"] in taken or run_distinguished(b) or \
                fam_correspondence(b):
            continue
        for act, ref in fam_act_pairs(b):
            cand.setdefault(i, []).append((act, ref))
    # candidate companies by (session, context, act, reference head)
    groups = {}
    for i, pairs in cand.items():
        b = beats[i]
        for act, ref in pairs:
            key = (b["sess"], ctx_label(b), act, ref["head"])
            groups.setdefault(key, {}).setdefault(ref["key"], []).append(i)
    companies = []
    for (sess, ctx, act, head), by_form in groups.items():
        # forms resolve within their owner: an owner's unmodified
        # forms attach to its one modified form (the short form
        # names the owner's object; the fuller form names which);
        # where two modified forms of one owner compete, the group
        # splits by form and the unmodified forms attach to none —
        # a reference is not guessed
        by_owner = {}
        for f in by_form:
            by_owner.setdefault(f[0], []).append(f)
        keep = []
        for owner, oforms in by_owner.items():
            modified = [f for f in oforms if f[1]]
            if len(modified) == 1:
                keep.append((modified[0], oforms))
            elif not modified:
                keep.append((oforms[0], oforms))
            else:
                keep.extend((f, [f]) for f in modified)
        for f, attach in keep:
            idxs = sorted({i for g in attach for i in by_form[g]})
            ref0 = None
            for i in idxs:
                for act2, ref in cand[i]:
                    if act2 == act and ref["key"] == f:
                        ref0 = ref
                        break
                if ref0 is not None:
                    break
            if ref0 is None:
                for i in idxs:
                    for act2, ref in cand[i]:
                        if act2 == act:
                            ref0 = ref
                            break
                    if ref0 is not None:
                        break
            companies.append({"sess": sess, "ctx": ctx, "act": act,
                              "head": head, "form": f, "ref": ref0,
                              "idxs": idxs})
    # the owner-short-form merge: a company whose reference is an
    # owner alone merges into the company that owner owns, where
    # exactly one stands in the same (session, context, act)
    merged = []
    for c in companies:
        owner_form = c["form"][2] if not c["form"][0] and \
            not c["form"][1] else None
        target = None
        if owner_form:
            owners = [d for d in companies
                      if d is not c and d["sess"] == c["sess"] and
                      d["ctx"] == c["ctx"] and d["act"] == c["act"] and
                      d["form"][0].lower() == owner_form.lower()]
            if len(owners) == 1:
                target = owners[0]
        if target is not None:
            target["idxs"] = sorted(set(target["idxs"]) | set(c["idxs"]))
        else:
            merged.append(c)
    companies = merged
    # the nominal merge: a nominal company (event noun, no verb)
    # keys to the verbal company of its (session, context,
    # reference) whose members perform that event noun, where
    # exactly one such company stands
    merged = []
    for c in companies:
        ev, stem = c["act"]
        target = None
        if stem is None and ev:
            verbal = [d for d in companies
                      if d is not c and d["sess"] == c["sess"] and
                      d["ctx"] == c["ctx"] and d["form"] == c["form"] and
                      d["act"][0] == ev and d["act"][1] is not None and
                      sum(1 for i in d["idxs"]
                          if re.search(r"\b" + re.escape(ev) + r"\b",
                                       beats[i]["label"], re.I))
                      >= (len(d["idxs"]) + 1) // 2]
            if len(verbal) == 1:
                target = verbal[0]
        if target is not None:
            target["idxs"] = sorted(set(target["idxs"]) | set(c["idxs"]))
        else:
            merged.append(c)
    # a family is a COMPANY — the round form: its members differ
    # in seat. A single seat's repeated receipts, differing in
    # their objects (the Relay's gate entries: settlements, a
    # check, a ruling, a HEAD — one seat, four objects), are a
    # series, not a round, and denominate nothing under route two
    def _fam_company(idxs):
        return len({run_slot_of(beats[i]) for i in idxs} - {None}) >= 2
    companies = [c for c in merged
                 if len(c["idxs"]) >= FAM_MIN_SIZE and _fam_company(c["idxs"])]
    companies.sort(key=lambda c: (-len(c["idxs"]), c["idxs"][0]))
    # companies claim their beats in order; a claimed beat is not
    # claimed again, and a company left under the size by claiming
    # does not denominate
    claimed, live = set(), []
    for c in companies:
        idxs = [i for i in c["idxs"] if beats[i]["id"] not in claimed]
        if len(idxs) < FAM_MIN_SIZE:
            continue
        c = dict(c, idxs=idxs)
        claimed.update(beats[i]["id"] for i in idxs)
        live.append(c)
    # the amendment-break: split each company at any amender
    # standing between its members
    chains = []
    for c in live:
        idxs = c["idxs"]
        cur = [idxs[0]]
        for a, nxt in zip(idxs, idxs[1:]):
            if any(fam_amender(beats[j], c["ref"], c["act"])
                   for j in range(a + 1, nxt)):
                chains.append((c, cur))
                cur = [nxt]
            else:
                cur.append(nxt)
        chains.append((c, cur))
    chains = [ch for ch in chains
              if len(ch[1]) >= FAM_MIN_SIZE and _fam_company(ch[1])]
    # THE ENUMERATION FALLBACK (pair 22): if the discharge test
    # denominated no discharge family — the derived disposition
    # did not fire — the receipts the test marks are denominated
    # by ENUMERATION instead: the marked, still-undenominated
    # question performances are listed as an enumerated family,
    # denominated as enumeration on the census's face. The third
    # outcome — the form left for a sitter to discover — is not
    # lawful (the weighing, §III), so one of the two dispositions
    # always stands.
    if not any(c["act"][1] == "discharge" for c, _ in chains):
        claimed_ids = {beats[i]["id"] for _, idxs in chains for i in idxs}
        enum_groups = {}
        for i, pairs in cand.items():
            if beats[i]["id"] in claimed_ids:
                continue
            for act, ref in pairs:
                if act[1] == "discharge" and ref["head"] == "question":
                    key = (beats[i]["sess"], ctx_label(beats[i]),
                           ref["key"])
                    enum_groups.setdefault(key, []).append(i)
        for (sess, ctx, _rk), idxs in sorted(enum_groups.items()):
            idxs = sorted(set(idxs))
            if len(idxs) < FAM_MIN_SIZE or not _fam_company(idxs):
                continue
            act = ref = None
            for i in idxs:
                for a2, r2 in cand[i]:
                    if a2[1] == "discharge" and r2["head"] == "question":
                        act, ref = a2, r2
                        break
                if ref is not None:
                    break
            comp = {"sess": sess, "ctx": ctx, "act": act,
                    "head": "question", "form": ref["key"], "ref": ref,
                    "idxs": idxs, "enumerated": True}
            chains.append((comp, idxs))
    chains.sort(key=lambda ch: ch[1][0])
    per_beat, census = {}, {}
    for n, (c, idxs) in enumerate(chains, 1):
        fid = f"fam-{n:02d}"
        ref, act = c["ref"], c["act"]
        label = fam_label_for(act, ref, idxs, beats)
        w0, w1 = wins[idxs[0]], wins[idxs[-1]]
        span_s = None
        if w0 is not None and w1 is not None:
            span_s = round(max(0.0, (w1[1] - w0[0]).total_seconds()), 1)
        delta = [beats[i]["id"] for i in idxs
                 if ref["head"] != "question" or
                 pair16_act_key(beats[i]) != (ref["form"], act[1])]
        census[fid] = {"sess": c["sess"], "ctx": c["ctx"],
                       "reference": ref["form"] if ref["head"] == "question"
                       else "the " + ref["form"],
                       "act": fam_act_display(act), "label": label,
                       "members": len(idxs),
                       "first": beats[idxs[0]]["id"],
                       "last": beats[idxs[-1]]["id"], "span_s": span_s,
                       "delta": len(delta), "delta_members": delta}
        if c.get("enumerated"):
            census[fid]["enumerated"] = True
        for i in idxs:
            per_beat[beats[i]["id"]] = (fid, label, run_slot_of(beats[i]),
                                        len(idxs), span_s)
    return per_beat, census

# --- recesses (the Author's direction, 2026-12-14 19:00 CST) -----------------
# The recess windows of record: spans the record itself denominates
# as a recess — the session standing recessed on the Author's ruling
# while the trigger-owning churches worked on. Each window carries
# its ruling and its working seats (the seats that did NOT stand
# down), named as the shell's graph names them: the seat's display
# name for the card, its node id for the staging. A beat is
# denominated recess when its attested window falls wholly inside
# a window; the denomination is the record's, read from its times —
# no beat is placed in a window by hand.
RECESS_WINDOWS = [
    {"id": "recess-s8-1", "sess": 8,
     "start": "2026-12-14T17:43:00-06:00", "end": "2026-12-14T18:36:00-06:00",
     "ruling": "the Author's ruling",
     "working_seats": [{"name": "the Temporalists", "node": "s-later"},
                       {"name": "the Beatists", "node": "s-beat"}]},
]
RECESS_BOUNDS = [(datetime.fromisoformat(w["start"]),
                  datetime.fromisoformat(w["end"]), w) for w in RECESS_WINDOWS]

# --- the E4 census (pair 35 — the span denominated at depth) ---------------
# Pair 34 weighed the denomination over the post-freeze span, and
# the Intentionalists — the span's denominating seat under the
# standing division — filed the census the build is built against
# (spirit-session8-e4-census.md; the data at graph/data/
# e4-census.json): the span's rounds as processions (each round in
# two movements, its openings and its positions, membership
# mechanical from the per-beat ledger denomination), its
# restatements as route-two families under the state-change guard
# (a member restates an act whose standing was changed, if at
# all, at its distinguished entry; no member changes standing
# itself), its template carriages as route-one runs, its
# distinctions standing individually at full weight, and no
# stretches — the census's eyeball, run over the whole span,
# found its clerical register never runs unbroken between story
# events at stretch scale: the longest residue runs are
# three-beat episodes, and everything longer resolves into
# restatements, round movements, or template carriages. The
# finding is printed in the accounting, not papered over.
#
# This stage supersedes the standing routes over the span: their
# shapes were cut for the frozen spans' artefact-style labels,
# and over the span's message-style labels they caught three
# runs and thirteen beats. Those stamps are subsumed — popped
# here, their census entries repaired or retired — and the
# census's objects are stamped in their place, in the same
# shapes the standing routes stamp, so the pricing, the passage
# lever at the Record, and the shell read them identically.
# The stage reconciles over the whole span (the Relay's
# condition, adopted in pair 34's weighing): every derived beat
# of the span accounted exactly once — denominated, or standing
# at full weight as a distinction; none lost, none merged out
# of existence, none counted twice. A disagreement is collected
# into the accounting's defects and named on the artefact's
# face. The tail beaten at the final build denominates with the
# span: s8-b5-773 (pair 30's weighing record) and s8-b5-774
# (the final build's dispatch) stand as distinctions, as every
# weighing record and founding dispatch stands.

E4_TAIL_DISTINCTIONS = ("s8-b5-773", "s8-b5-774")


def _e4_num(bid):
    return int(bid.rsplit("-", 1)[1])


def _e4_span_s(members, win_of):
    w0 = win_of.get(members[0])
    w1 = win_of.get(members[-1])
    if w0 is None or w1 is None:
        return None
    return round(max(0.0, (w1[1] - w0[0]).total_seconds()), 1)


def denominate_e4_census(beats, wins, proc_by_id, run_by_id, fam_by_id,
                         stretch_by_id, proc_census, run_census, fam_census):
    """Apply the Intentionalists' census over the post-freeze span.
    Mutates the denomination maps and censuses in place; returns
    the accounting the artefact prints as e4_census."""
    census = json.loads(E4_CENSUS_PATH.read_text(encoding="utf-8"))
    by_id = {b["id"]: b for b in beats}
    win_of = {b["id"]: w for b, w in zip(beats, wins)}
    span_ids = [b["id"] for b in beats
                if b["sess"] == 8 and 188 <= _e4_num(b["id"]) <= 774]
    span_set = set(span_ids)
    # pair 39: the successor tail (s8-b5-775 onward) stands outside
    # this census's world — the stage's accounting reads on the
    # ledger as it stood at the pair-35 freeze, the tail's own
    # census accounting standing beside it in tail_census
    tail_world = {b["id"] for b in beats
                  if b["sess"] == 8 and _e4_num(b["id"]) >= 775}

    def denominated(dmaps):
        out = set()
        for d in dmaps:
            out |= set(d)
        return out - tail_world

    before_all = denominated((proc_by_id, run_by_id, fam_by_id,
                              stretch_by_id))
    before_span = before_all & span_set

    # subsume the standing routes' treatment of the span
    affected = {"run": set(), "fam": set(), "proc": set()}
    for d, key in ((proc_by_id, "proc"), (run_by_id, "run"),
                   (fam_by_id, "fam")):
        for bid in [k for k in d if k in span_set]:
            affected[key].add(d.pop(bid)[0])
    for bid in [k for k in stretch_by_id if k in span_set]:
        stretch_by_id.pop(bid)
    # repair the standing censuses: an entry that lost members is
    # re-counted from its remaining members; an emptied entry is
    # retired (the three thin runs over the span retire here)
    for d, cens, key in ((run_by_id, run_census, "run"),
                         (fam_by_id, fam_census, "fam")):
        for oid in affected[key]:
            if oid not in cens:
                continue
            rest = [bid for bid, v in sorted(
                d.items(), key=lambda kv: beats.index(by_id[kv[0]]))
                if v[0] == oid]
            if not rest:
                del cens[oid]
                continue
            cens[oid]["members"] = len(rest)
            cens[oid]["first"] = rest[0]
            cens[oid]["last"] = rest[-1]
            cens[oid]["span_s"] = _e4_span_s(rest, win_of)
            for slot, bid in enumerate(rest):
                v = d[bid]
                d[bid] = (v[0], v[1], slot, len(rest), cens[oid]["span_s"])
    for oid in affected["proc"]:
        if oid in proc_census:
            rest = [bid for bid, v in proc_by_id.items() if v[0] == oid]
            if not rest:
                del proc_census[oid]
            else:
                proc_census[oid]["members"] = len(rest)

    def seat_surface(bid):
        loc = (by_id[bid].get("citation") or {}).get("loc", "")
        return loc.split(" → ")[0].strip() or "each church"

    def cap(name):
        return name[:1].upper() + name[1:]

    defects = []
    claimed = {}
    counts = {"procession": [0, 0], "family": [0, 0], "run": [0, 0]}

    def claim(bid, objname):
        if bid not in span_set:
            defects.append(f"{bid} claimed by {objname} is not a span beat")
        if bid in claimed:
            defects.append(f"{bid} claimed twice: {claimed[bid]} and {objname}")
        claimed[bid] = objname

    counters = {"procession": 0, "family": 0, "run": 0}
    for obj in census["objects"]:
        otype, name = obj["type"], obj["name"]
        members = [m for m in obj["members"] if m in by_id]
        members.sort(key=lambda bid: beats.index(by_id[bid]))
        for m in members:
            claim(m, name)
        if len(members) != len(obj["members"]):
            defects.append(f"{name}: {len(obj['members']) - len(members)} "
                           "member(s) absent from the derived ledger")
        if not members:
            continue
        span_s = _e4_span_s(members, win_of)
        label = cap(name)
        counters[otype] += 1
        counts[otype][0] += 1
        counts[otype][1] += len(members)
        if otype == "procession":
            rid = f"proc-s8-e4-{counters[otype]:02d}"
            seats = {seat_surface(m) for m in members}
            proc_census[rid] = {"family": "e4-procession", "sess": 8,
                                "ctx": "The Build", "members": len(members),
                                "seats": len(seats), "label": label}
            for m in members:
                proc_by_id[m] = (rid, seat_surface(m), label)
        elif otype == "family":
            fid = f"fam-e4-{counters[otype]:02d}"
            if ", " in name:
                reference, act = name.split(", ", 1)
            else:
                reference, act = name, "entered"
            fam_census[fid] = {"sess": 8, "ctx": "The Build",
                               "reference": reference, "act": act,
                               "label": label, "members": len(members),
                               "first": members[0], "last": members[-1],
                               "span_s": span_s, "delta": 0,
                               "delta_members": []}
            for slot, m in enumerate(members):
                fam_by_id[m] = (fid, label, slot, len(members), span_s)
        elif otype == "run":
            rid = f"run-e4-{counters[otype]:02d}"
            run_census[rid] = {"sess": 8, "template": name, "label": label,
                               "members": len(members),
                               "first": members[0], "last": members[-1],
                               "span_s": span_s}
            for slot, m in enumerate(members):
                run_by_id[m] = (rid, label, slot, len(members), span_s)

    distinctions = list(census["distinctions"]) + \
        [t for t in E4_TAIL_DISTINCTIONS if t in span_set]
    for bid in distinctions:
        claim(bid, "distinction")
    unaccounted = [bid for bid in span_ids if bid not in claimed]
    for bid in unaccounted:
        defects.append(f"{bid} accounted by no census object and no "
                       "distinction — the reconciliation fails on it")

    after_all = denominated((proc_by_id, run_by_id, fam_by_id,
                             stretch_by_id))
    members_total = counts["procession"][1] + counts["family"][1] + \
        counts["run"][1]
    return {
        "spec": "spirit-session8-e4-census.md — the Intentionalists' "
                "census over the post-freeze span, filed under pair 34's "
                "weighing and applied by pair 35's build (the First "
                "Church leading, the Intentionalists building); the "
                "census data rides at graph/data/e4-census.json",
        "span": {"beats": len(span_ids), "range": "s8-b5-188 → s8-b5-774",
                 "census_beats": len(census["distinctions"]) +
                 sum(len(o["members"]) for o in census["objects"]),
                 "tail_distinctions": [t for t in E4_TAIL_DISTINCTIONS
                                       if t in span_set]},
        "objects": {
            "processions": {"count": counts["procession"][0],
                            "members": counts["procession"][1]},
            "families": {"count": counts["family"][0],
                         "members": counts["family"][1]},
            "runs": {"count": counts["run"][0],
                     "members": counts["run"][1]},
            "stretches": {"count": 0, "members": 0}},
        "distinctions": len(distinctions),
        "members_total": members_total,
        "reconciliation": "every derived beat of the span accounted "
                          "exactly once — denominated as a member, or "
                          "standing at full weight as a distinction; "
                          "none lost, none merged out of existence, "
                          "none counted twice",
        "defects": defects,
        "stretches_finding": "the span forms no stretches: its clerical "
                             "register never runs unbroken between story "
                             "events at stretch scale — the longest "
                             "machinery-register residue runs are "
                             "three-beat episodes, and everything longer "
                             "resolves into restatements, round "
                             "movements, or template carriages. The "
                             "stretch law was applied; the finding is "
                             "the census's eyeball, printed rather than "
                             "manufactured around.",
        "yield": {"denominated_before": len(before_all),
                  "denominated_after": len(after_all),
                  "of": len(beats) - len(tail_world),
                  "span_denominated_before": len(before_span),
                  "span_denominated_after": len(after_all & span_set),
                  "span_of": len(span_ids)},
    }


def denominate_tail_census(beats, wins, proc_by_id, run_by_id,
                           fam_by_id, stretch_by_id, proc_census,
                           run_census, fam_census):
    """Apply the Intentionalists' tail census over the successor
    span (s8-b5-775 → s8-b5-972), as filed — the same path the E4
    census took at pair 35: the standing routes' treatment of the
    span is subsumed, the filed objects denominate, and the span
    reconciles (every beat accounted exactly once). Returns the
    accounting the artefact prints as tail_census, and the tail's
    two duplicate passages in the form the passage stage consumes
    (they enter the passages census as filed, not re-derived)."""
    census = json.loads(TAIL_CENSUS_PATH.read_text(encoding="utf-8"))
    by_id = {b["id"]: b for b in beats}
    win_of = {b["id"]: w for b, w in zip(beats, wins)}
    # the tail's span is the span its census filed — s8-b5-775 →
    # s8-b5-972. The closing span (973 onward) stands outside it,
    # denominated by its own census (denominate_closing_census),
    # as the tail stood outside the E4 census's world.
    span_ids = [b["id"] for b in beats
                if b["sess"] == 8 and 775 <= _e4_num(b["id"]) <= 972]
    span_set = set(span_ids)

    def denominated(dmaps):
        out = set()
        for d in dmaps:
            out |= set(d)
        return out

    before_all = denominated((proc_by_id, run_by_id, fam_by_id,
                              stretch_by_id))
    before_span = before_all & span_set

    affected = {"run": set(), "fam": set(), "proc": set()}
    for d, key in ((proc_by_id, "proc"), (run_by_id, "run"),
                   (fam_by_id, "fam")):
        for bid in [k for k in d if k in span_set]:
            affected[key].add(d.pop(bid)[0])
    for bid in [k for k in stretch_by_id if k in span_set]:
        stretch_by_id.pop(bid)
    for d, cens, key in ((run_by_id, run_census, "run"),
                         (fam_by_id, fam_census, "fam")):
        for oid in affected[key]:
            if oid not in cens:
                continue
            rest = [bid for bid, v in sorted(
                d.items(), key=lambda kv: beats.index(by_id[kv[0]]))
                if v[0] == oid]
            if not rest:
                del cens[oid]
                continue
            cens[oid]["members"] = len(rest)
            cens[oid]["first"] = rest[0]
            cens[oid]["last"] = rest[-1]
            cens[oid]["span_s"] = _e4_span_s(rest, win_of)
            for slot, bid in enumerate(rest):
                v = d[bid]
                d[bid] = (v[0], v[1], slot, len(rest), cens[oid]["span_s"])
    for oid in affected["proc"]:
        if oid in proc_census:
            rest = [bid for bid, v in proc_by_id.items() if v[0] == oid]
            if not rest:
                del proc_census[oid]
            else:
                proc_census[oid]["members"] = len(rest)

    def seat_surface(bid):
        loc = (by_id[bid].get("citation") or {}).get("loc", "")
        return loc.split(" → ")[0].strip() or "each church"

    def cap(name):
        return name[:1].upper() + name[1:]

    defects = []
    claimed = {}
    counts = {"procession": [0, 0], "family": [0, 0], "run": [0, 0]}

    def claim(bid, objname):
        if bid not in span_set:
            defects.append(f"{bid} claimed by {objname} is not a tail beat")
        if bid in claimed:
            defects.append(f"{bid} claimed twice: {claimed[bid]} and {objname}")
        claimed[bid] = objname

    counters = {"procession": 0, "family": 0, "run": 0}
    tail_passages = []
    for obj in census["objects"]:
        otype, name = obj["type"], obj["name"]
        if otype == "duplicate":
            claim(obj["telling"], name)
            for m in obj["roster"]:
                claim(m, name)
            tail_passages.append({
                "act_name": name, "head": obj.get("head"),
                "telling": obj["telling"],
                "roster": list(obj["roster"]),
                "riders": obj.get("riders") or {}})
            continue
        members = [m for m in obj["members"] if m in by_id]
        members.sort(key=lambda bid: beats.index(by_id[bid]))
        for m in members:
            claim(m, name)
        if len(members) != len(obj["members"]):
            defects.append(f"{name}: {len(obj['members']) - len(members)} "
                           "member(s) absent from the derived ledger")
        if not members:
            continue
        span_s = _e4_span_s(members, win_of)
        label = cap(name)
        counters[otype] += 1
        counts[otype][0] += 1
        counts[otype][1] += len(members)
        if otype == "procession":
            rid = f"proc-s8-tail-{counters[otype]:02d}"
            seats = {seat_surface(m) for m in members}
            proc_census[rid] = {"family": "tail-procession", "sess": 8,
                                "ctx": "The Build", "members": len(members),
                                "seats": len(seats), "label": label}
            for m in members:
                proc_by_id[m] = (rid, seat_surface(m), label)
        elif otype == "family":
            fid = f"fam-tail-{counters[otype]:02d}"
            if ", " in name:
                reference, act = name.split(", ", 1)
            else:
                reference, act = name, "entered"
            fam_census[fid] = {"sess": 8, "ctx": "The Build",
                               "reference": reference, "act": act,
                               "label": label, "members": len(members),
                               "first": members[0], "last": members[-1],
                               "span_s": span_s, "delta": 0,
                               "delta_members": []}
            for slot, m in enumerate(members):
                fam_by_id[m] = (fid, label, slot, len(members), span_s)
        elif otype == "run":
            rid = f"run-tail-{counters[otype]:02d}"
            run_census[rid] = {"sess": 8, "template": name, "label": label,
                               "members": len(members),
                               "first": members[0], "last": members[-1],
                               "span_s": span_s}
            for slot, m in enumerate(members):
                run_by_id[m] = (rid, label, slot, len(members), span_s)

    for bid in census["distinctions"]:
        claim(bid, "distinction")
    unaccounted = [bid for bid in span_ids if bid not in claimed]
    for bid in unaccounted:
        defects.append(f"{bid} accounted by no census object and no "
                       "distinction — the reconciliation fails on it")

    after_all = denominated((proc_by_id, run_by_id, fam_by_id,
                             stretch_by_id))
    members_total = counts["procession"][1] + counts["family"][1] + \
        counts["run"][1]
    accounting = {
        "spec": "spirit-session8-tail-census.md — the Intentionalists' "
                "census over the successor span, filed complete and "
                "applied as filed by pair 39's build (the "
                "Structuralists leading, the Beatists building); the "
                "census data rides at graph/data/tail-census.json; "
                "the per-beat kinds and standings stand at "
                "spirit-session8-tail-denominations.json",
        "span": {"beats": len(span_ids),
                 "range": "s8-b5-775 → s8-b5-972",
                 "census_beats": len(census["distinctions"]) +
                 sum(len(o.get("members") or
                         [o["telling"]] + list(o["roster"]))
                     for o in census["objects"])},
        "objects": {
            "processions": {"count": counts["procession"][0],
                            "members": counts["procession"][1]},
            "families": {"count": counts["family"][0],
                         "members": counts["family"][1]},
            "runs": {"count": counts["run"][0],
                     "members": counts["run"][1]},
            "passages": {"count": len(tail_passages),
                         "members": sum(1 + len(p["roster"])
                                        for p in tail_passages)}},
        "distinctions": len(census["distinctions"]),
        "members_total": members_total,
        "reconciliation": "every derived beat of the tail accounted "
                          "exactly once — denominated as a member, a "
                          "passage delivery, or standing at full "
                          "weight as a distinction; none lost, none "
                          "merged, none counted twice",
        "defects": defects,
        "carry_forward": "pair 36's own priced half had not landed "
                         "when the span closed and denominates in "
                         "the next span (the Relay's tail-derivation "
                         "face; the tail census §2 records it) — a "
                         "named carry-forward, not chased in this "
                         "build",
        # the yield's denominator reads the ledger as it stood at
        # the tail's own freeze — the closing world (973 onward)
        # excluded, as this stage's world was excluded from the
        # E4 census's denominator — so pair 39's printed figures
        # stand unchanged on the completed ledger
        "yield": {"denominated_before": len(before_all),
                  "denominated_after": len(after_all),
                  "of": sum(1 for b in beats
                            if not (b["sess"] == 8
                                    and _e4_num(b["id"]) >= 973)),
                  "span_denominated_before": len(before_span),
                  "span_denominated_after": len(after_all & span_set),
                  "span_of": len(span_ids)},
    }
    return accounting, tail_passages


def denominate_closing_census(beats, wins, proc_by_id, run_by_id,
                              fam_by_id, stretch_by_id, proc_census,
                              run_census, fam_census):
    """Apply the closing census over the closing span
    (s8-b5-973 → s8-b5-1155) — the same path the E4 and tail
    censuses took: the standing routes' treatment of the span is
    subsumed, the census's objects denominate, and the span
    reconciles (every beat accounted exactly once). The span's
    two halves stand on two bases, both printed on the artefact's
    face: the closing extension (973 → 1040) denominated per-beat
    by the Intentionalists as filed (their denomination pass and
    its denominations JSON), its objects adjudicated from that
    pass's shape account; the final segment (1041 → 1155)
    denominated by the standing routes in this build — the
    Intentionalists' denomination of the final segment had not
    landed when the census was taken — its objects adjudicated
    from the Relay's final-segment derivation and the beats' own
    faces (build/recovery/census_closing.py composes the census
    data at graph/data/closing-census.json and reconciles it
    before this stage reads it). Returns the accounting the
    artefact prints as closing_census, and the span's two
    duplicate passages in the form the passage stage consumes."""
    census = json.loads(CLOSING_CENSUS_PATH.read_text(encoding="utf-8"))
    by_id = {b["id"]: b for b in beats}
    win_of = {b["id"]: w for b, w in zip(beats, wins)}
    span_ids = [b["id"] for b in beats
                if b["sess"] == 8 and _e4_num(b["id"]) >= 973]
    span_set = set(span_ids)

    def denominated(dmaps):
        out = set()
        for d in dmaps:
            out |= set(d)
        return out

    before_all = denominated((proc_by_id, run_by_id, fam_by_id,
                              stretch_by_id))
    before_span = before_all & span_set

    affected = {"run": set(), "fam": set(), "proc": set()}
    for d, key in ((proc_by_id, "proc"), (run_by_id, "run"),
                   (fam_by_id, "fam")):
        for bid in [k for k in d if k in span_set]:
            affected[key].add(d.pop(bid)[0])
    for bid in [k for k in stretch_by_id if k in span_set]:
        stretch_by_id.pop(bid)
    for d, cens, key in ((run_by_id, run_census, "run"),
                         (fam_by_id, fam_census, "fam")):
        for oid in affected[key]:
            if oid not in cens:
                continue
            rest = [bid for bid, v in sorted(
                d.items(), key=lambda kv: beats.index(by_id[kv[0]]))
                if v[0] == oid]
            if not rest:
                del cens[oid]
                continue
            cens[oid]["members"] = len(rest)
            cens[oid]["first"] = rest[0]
            cens[oid]["last"] = rest[-1]
            cens[oid]["span_s"] = _e4_span_s(rest, win_of)
            for slot, bid in enumerate(rest):
                v = d[bid]
                d[bid] = (v[0], v[1], slot, len(rest), cens[oid]["span_s"])
    for oid in affected["proc"]:
        if oid in proc_census:
            rest = [bid for bid, v in proc_by_id.items() if v[0] == oid]
            if not rest:
                del proc_census[oid]
            else:
                proc_census[oid]["members"] = len(rest)

    def seat_surface(bid):
        loc = (by_id[bid].get("citation") or {}).get("loc", "")
        return loc.split(" → ")[0].strip() or "each church"

    def cap(name):
        return name[:1].upper() + name[1:]

    defects = []
    claimed = {}
    counts = {"procession": [0, 0], "family": [0, 0], "run": [0, 0]}

    def claim(bid, objname):
        if bid not in span_set:
            defects.append(f"{bid} claimed by {objname} is not a "
                           "closing beat")
        if bid in claimed:
            defects.append(f"{bid} claimed twice: {claimed[bid]} "
                           f"and {objname}")
        claimed[bid] = objname

    counters = {"procession": 0, "family": 0, "run": 0}
    closing_passages = []
    for obj in census["objects"]:
        otype, name = obj["type"], obj["name"]
        if otype == "duplicate":
            claim(obj["telling"], name)
            for m in obj["roster"]:
                claim(m, name)
            closing_passages.append({
                "act_name": name, "head": obj.get("head"),
                "telling": obj["telling"],
                "roster": list(obj["roster"]),
                "riders": obj.get("riders") or {}})
            continue
        members = [m for m in obj["members"] if m in by_id]
        members.sort(key=lambda bid: beats.index(by_id[bid]))
        for m in members:
            claim(m, name)
        if len(members) != len(obj["members"]):
            defects.append(f"{name}: {len(obj['members']) - len(members)} "
                           "member(s) absent from the derived ledger")
        if not members:
            continue
        span_s = _e4_span_s(members, win_of)
        label = cap(name)
        counters[otype] += 1
        counts[otype][0] += 1
        counts[otype][1] += len(members)
        if otype == "procession":
            rid = f"proc-s8-close-{counters[otype]:02d}"
            seats = {seat_surface(m) for m in members}
            proc_census[rid] = {"family": "closing-procession",
                                "sess": 8, "ctx": "The Build",
                                "members": len(members),
                                "seats": len(seats), "label": label}
            for m in members:
                proc_by_id[m] = (rid, seat_surface(m), label)
        elif otype == "family":
            fid = f"fam-close-{counters[otype]:02d}"
            if ", " in name:
                reference, act = name.split(", ", 1)
            else:
                reference, act = name, "entered"
            fam_census[fid] = {"sess": 8, "ctx": "The Build",
                               "reference": reference, "act": act,
                               "label": label, "members": len(members),
                               "first": members[0], "last": members[-1],
                               "span_s": span_s, "delta": 0,
                               "delta_members": []}
            for slot, m in enumerate(members):
                fam_by_id[m] = (fid, label, slot, len(members), span_s)
        elif otype == "run":
            rid = f"run-close-{counters[otype]:02d}"
            run_census[rid] = {"sess": 8, "template": name,
                               "label": label, "members": len(members),
                               "first": members[0], "last": members[-1],
                               "span_s": span_s}
            for slot, m in enumerate(members):
                run_by_id[m] = (rid, label, slot, len(members), span_s)

    for bid in census["distinctions"]:
        claim(bid, "distinction")
    unaccounted = [bid for bid in span_ids if bid not in claimed]
    for bid in unaccounted:
        defects.append(f"{bid} accounted by no census object and no "
                       "distinction — the reconciliation fails on it")

    after_all = denominated((proc_by_id, run_by_id, fam_by_id,
                             stretch_by_id))
    members_total = counts["procession"][1] + counts["family"][1] + \
        counts["run"][1]
    accounting = {
        "spec": "the closing census (build/recovery/census_closing.py; "
                "data at graph/data/closing-census.json), applied by "
                "this build through the E4/tail path: the closing "
                "extension denominated per-beat by the Intentionalists "
                "as filed (spirit-session8-closing-extension-"
                "denomination-pass.md; spirit-session8-closing-"
                "extension-denominations.json — 68 of 68, all "
                "standing); the final segment denominated by the "
                "standing routes in this build, the Intentionalists' "
                "denomination of the final segment not having landed "
                "when the census was taken (the staging tree checked "
                "2026-12-15 — no spirit-session8-final-segment file "
                "stands), its objects adjudicated from the Relay's "
                "final-segment derivation (relay-session8-final-"
                "segment-derivation.md §3) and the beats' own faces",
        "span": {"beats": len(span_ids),
                 "range": "s8-b5-973 → s8-b5-1155",
                 "census_beats": len(census["distinctions"]) +
                 sum(len(o.get("members") or
                         [o["telling"]] + list(o["roster"]))
                     for o in census["objects"])},
        "objects": {
            "processions": {"count": counts["procession"][0],
                            "members": counts["procession"][1]},
            "families": {"count": counts["family"][0],
                         "members": counts["family"][1]},
            "runs": {"count": counts["run"][0],
                     "members": counts["run"][1]},
            "passages": {"count": len(closing_passages),
                         "members": sum(1 + len(p["roster"])
                                        for p in closing_passages)}},
        "distinctions": len(census["distinctions"]),
        "members_total": members_total,
        "reconciliation": "every derived beat of the closing span "
                          "accounted exactly once — denominated as "
                          "a member, a passage delivery, or standing "
                          "at full weight as a distinction; none "
                          "lost, none merged, none counted twice",
        "defects": defects,
        "carry_forward": "none: pair 36's priced half, carried "
                         "forward on the tail census's face, stands "
                         "discharged in this span at s8-b5-985; this "
                         "build's own landing is not beaten in the "
                         "ledger it lands — a derivation does not "
                         "cite itself — and enters the record on "
                         "arrival, as every build's has",
        "yield": {"denominated_before": len(before_all),
                  "denominated_after": len(after_all),
                  "of": len(beats),
                  "span_denominated_before": len(before_span),
                  "span_denominated_after": len(after_all & span_set),
                  "span_of": len(span_ids)},
    }
    return accounting, closing_passages


def recess_of(b):
    """The recess window a beat's attested time falls wholly inside,
    or None. Session-precision beats carry no attested instant and
    are never denominated."""
    w = window(b)
    if w is None:
        return None
    for lo, hi, win in RECESS_BOUNDS:
        if lo <= w[0] and w[1] <= hi:
            return win
    return None

def window(b):
    """Attested time window [lo, hi] as datetimes, or None (session precision)."""
    if b["t_precision"] in ("minute", "second"):
        t = datetime.fromisoformat(b["t"])
        return (t, t)
    if b["t_precision"] == "bracketed":
        lo, hi = b["t_bracket"]
        return (datetime.fromisoformat(lo), datetime.fromisoformat(hi))
    return None

# ---------------------------------------------------------------------
# PAIR 39 (§1) — THE PASSAGE DENOMINATION (session8-pair38-weighing-
# record.md §1, adopted): the deliveries of ONE act, beaten once per
# delivery, denominate as a passage — a family under route two whose
# key is the act itself. Membership is exact identity of the ACT after
# a denominated normalization, computed — never resemblance, judged.
# The state-change guard, in delivery form: a delivery that adds
# content, or whose receipt changes knowledge or standing beyond the
# act itself, is NOT a member — a distinction at its own entry; on
# doubt the delivery stands alone (the split bias). The derivation
# does not change: every transmission remains a beat, and the
# reconciliation stays auditable only because they stand severally.
# The census test runs over the source records' citations: the same
# transmission recorded in complementary transcript homes.
#
# THE NORMALIZATION'S SCOPE (printed on the census, per §1): applied
# to a delivery's label to extract its substance signature, it strips
# ONLY (N1) the carriage clause "(duplicate carriage of seq N …)" —
# transmission metadata on the label's face; (N2) a leading
# attribution naming this record's sender (keyed to the record —
# see the note at SHAPE A below);
# (N3) routing clauses naming the transmission itself — "(sent |
# routed | carried | delivered) to <address list>" up to the clause's
# end; (N4) case, punctuation, and whitespace. It never touches the
# act's verbs, objects, figures, or clauses. The substance signature
# is the label's content tokens (words and numerals of length > 1)
# less a printed clerical stoplist (articles, prepositions, copulas).
#
# SHAPE A — sender-home / addressee-home (ALL legs required): A1 the
# same sender (the citation loc's sender, seat-normalized); A2
# complementary homes — one record stands in the sender's home chat,
# the other in the home chat of the seat its own loc names as
# addressee; A3 the same attested instant (both records second-
# precision, timestamps identical — the two records of one
# transmission are stamped with the transmission's moment); A4
# substance containment >= 0.60 (|A∩B| / min(|A|,|B|) over the
# normalized signatures). N2 is keyed to the record: it strips a
# leading attribution only where the attribution names THIS record's
# sender (the name as its citation's loc gives it, or the sender's
# seat name) — a shape-only strip cannot tell an address header from
# the act's own opening words (the acceptance case's second label
# opens with its subject, "Figure correction on Video B's catch",
# which is the act's text, not furniture).
# SHAPE B — the two-print carriage (ALL legs required): B1 a member's
# label carries "(duplicate carriage of seq N …)" with N equal to
# another beat's citation line exactly (the record's own
# denomination — a computed key match, exact by citation; substance
# containment is not applied, and the census prints it as
# not-applicable with the reason); B2 the same sender, the same loc,
# the same attested instant; B3 the two records stand in different
# home chats of the same addressee seat (the seat's several prints).
# A set failing any leg stands alone. Candidates failing only A4, or
# failing A3 by seconds with high containment, print in the census as
# named not-taken, with their figures (the gap-naming duty).

SEAT_OF_CHAT = {
    "Holy Office": "Holy Office", "main": "main",
    "DepthDriver HQ": "Relay", "Video A": "Editors",
    "Video B": "Editors", "Design Inbox": "Mystics",
    "WhatDwellsBelow hub": "Intentionalists",
    "GameRight": "Structuralists", "Marketing": "Receptionists",
    "Cutter": "Letter", "Timelapse Trailer": "Temporalists",
    "Isekai": "Beatists", "First Church": "First Church",
    "Man on the Street": "Street",
}
NAME_SEAT = {"Main": "main", "DepthDriver HQ": "Relay",
             "Church of the Letter": "Letter"}

def seat_of_name(raw):
    s = re.sub(r"^the\s+", "", (raw or "").strip(), flags=re.I)
    s = re.sub(r"\s*\((?:Video [AB] print|the .*? print)\)\s*$", "", s)
    return NAME_SEAT.get(s, s)

def chat_key_of(file):
    f = file or ""
    if f.startswith("chat/"):
        f = f[len("chat/"):]
    return f.split(" chat (")[0]

CLERICAL_STOP = set(
    "the a an of to and or is are was were as at on in its it this "
    "that with from by for be been has have had not no".split())

def substance(label, sender_names=()):
    """The label's substance signature under the printed
    normalization (N1–N4 above). N2 strips a leading attribution
    only where it names this record's sender (sender_names: the
    loc's sender string and its seat name)."""
    s = re.sub(r"\(duplicate carriage of seq \d+[^)]*\)", " ", label)
    for name in sorted(sender_names, key=len, reverse=True):
        if not name:
            continue
        s = re.sub(r"^(?:the\s+)?" + re.escape(name) + r"['’]?\s+",
                   " ", s, count=1, flags=re.I)
    s = re.sub(r"\(?(?:sent|routed|carried|delivered) to (?:the )?"
               r"[A-Z][\w'’]*(?:\s+(?:in both names|and \w+))?\s*"
               r"(?=[:;—–-]|\.$|$)", " ", s)
    toks = re.findall(r"[a-z0-9]+(?:[.'’][a-z0-9]+)*", s.lower())
    return {t for t in toks if len(t) > 1 and t not in CLERICAL_STOP}

def denominate_passages(beats, wins, proc_by_id, run_by_id, fam_by_id,
                        stretch_by_id, proc_census, run_census,
                        fam_census, stretch_census, tail_passages,
                        closing_passages=()):
    """The pair-39 passage stage. The census of record is the
    Intentionalists' filed duplicate census over the post-freeze
    span (spirit-session8-duplicate-census.md/.json — eight
    passages) composed with the tail census's two passages, applied
    as filed; the build's own computed sweep (shapes A and B, the
    test denominated in the section comment above) runs over the
    pre-tail ledger as the reconciliation's second read: every set
    either agrees, or the disagreement is printed in the census
    meta as a named gap — never absorbed silently. The composition
    is the filed one: the telling member keeps every standing
    membership and the act tells from it at every cut; a roster
    member's standing memberships are VACATED in favour of its
    roster standing (the round maps and censuses are repaired in
    place, as the E4 stage repaired them), and the roster member
    presents nowhere — it appears exactly once, as a roster entry
    on its telling member's face. Returns (census, meta,
    telling_by_id, roster_ids)."""
    order = {b["id"]: i for i, b in enumerate(beats)}
    by_id = {b["id"]: b for b in beats}
    win_of = {b["id"]: w for b, w in zip(beats, wins)}
    tail_set = {b["id"] for b in beats
                if b["sess"] == 8 and _e4_num(b["id"]) >= 775}

    # --- the computed sweep (pre-tail ledger) --------------------
    recs = []
    for b in beats:
        if b["id"] in tail_set:
            continue
        cit = b.get("citation") or {}
        file = cit.get("file") or ""
        if not file.startswith("chat/"):
            continue
        loc = cit.get("loc") or ""
        if " → " not in loc:
            continue
        sender_raw, addr_raw = loc.split(" → ", 1)
        chat = chat_key_of(file)
        seat = SEAT_OF_CHAT.get(chat)
        if seat is None:
            continue
        sender = seat_of_name(sender_raw)
        addr = seat_of_name(addr_raw)
        home = ("sender" if seat == sender else
                "addressee" if seat == addr else None)
        w = window(b)
        recs.append({"beat": b, "chat": chat, "seat": seat,
                     "sender": sender, "addr": addr, "home": home,
                     "loc": loc, "line": cit.get("line"),
                     "anchor": cit.get("anchor"), "file": file,
                     "t": w[0] if w else None, "win": w,
                     "prec": b["t_precision"],
                     "toks": substance(
                         b["label"],
                         {re.sub(r"^the\s+", "", sender_raw.strip(),
                                 flags=re.I), sender})})
    rec_of = {r["beat"]["id"]: r for r in recs}
    by_line = {}
    for r in recs:
        if r["line"] is not None:
            by_line.setdefault(r["line"], []).append(r)
    used = set()
    computed = []       # (shape, [recs], evidence)
    not_taken = []
    for r in recs:
        m = re.search(r"\(duplicate carriage of seq (\d+)",
                      r["beat"]["label"])
        if not m:
            continue
        n = int(m.group(1))
        mates = [x for x in by_line.get(n, [])
                 if x["beat"]["id"] != r["beat"]["id"]]
        if len(mates) != 1:
            not_taken.append({
                "beats": [r["beat"]["id"]], "shape": "B",
                "reason": f"carriage clause names seq {n}, which "
                          f"resolves to {len(mates)} records — the "
                          "key does not compute; the delivery stands "
                          "alone"})
            continue
        o = mates[0]
        legs = {"B1": True,
                "B2": (o["sender"] == r["sender"] and o["loc"] == r["loc"]
                       and o["t"] == r["t"]),
                "B3": (o["file"] != r["file"] and o["seat"] == r["seat"])}
        pair = sorted([o, r], key=lambda x: order[x["beat"]["id"]])
        if all(legs.values()):
            if any(x["beat"]["id"] in used for x in pair):
                continue
            used.update(x["beat"]["id"] for x in pair)
            computed.append(("B", pair,
                             {"legs": legs, "containment": None,
                              "containment_note":
                                  "not applied — membership is the "
                                  "record's own denomination, exact "
                                  "by citation (leg B1)"}))
        else:
            not_taken.append({
                "beats": [x["beat"]["id"] for x in pair], "shape": "B",
                "reason": "shape-B legs failed: " +
                          ", ".join(k for k, v in legs.items() if not v)})
    cands = []
    for i, a in enumerate(recs):
        for c in recs[i + 1:]:
            if a["sender"] != c["sender"] or a["chat"] == c["chat"]:
                continue
            if {a["home"], c["home"]} != {"sender", "addressee"}:
                continue
            if a["t"] is None or c["t"] is None:
                continue
            dt = abs((a["t"] - c["t"]).total_seconds())
            if dt > 300:
                continue
            inter = len(a["toks"] & c["toks"])
            denom = min(len(a["toks"]), len(c["toks"])) or 1
            cont = inter / denom
            legs = {"A1": True, "A2": True,
                    "A3": dt == 0 and a["prec"] == "second"
                          and c["prec"] == "second",
                    "A4": cont >= 0.60}
            cands.append((all(legs.values()), cont, dt, legs, a, c))
    cands.sort(key=lambda x: (not x[0], -x[1]))
    for taken, cont, dt, legs, a, c in cands:
        pair = sorted([a, c], key=lambda x: order[x["beat"]["id"]])
        ids = [x["beat"]["id"] for x in pair]
        if taken:
            if any(i in used for i in ids):
                continue
            used.update(ids)
            computed.append(("A", pair,
                             {"legs": legs,
                              "containment": round(cont, 2),
                              "delta_s": dt}))
        elif cont >= 0.30:
            not_taken.append({
                "beats": ids, "shape": "A",
                "containment": round(cont, 2), "delta_s": dt,
                "reason": "legs failed: " +
                          ", ".join(k for k, v in legs.items()
                                    if not v) +
                          " — the deliveries stand alone (the split "
                          "bias)"})

    # --- the filed census of record -------------------------------
    filed = json.loads(DUP_CENSUS_PATH.read_text(encoding="utf-8"))
    final = []          # dicts: telling, roster, act_name, label,
                        # shape, evidence, riders
    for p in filed["passages"]:
        ev = p["evidence"]
        final.append({
            "telling": p["telling"], "roster": list(p["roster"]),
            "act_name": p["act"],
            "label": by_id[p["telling"]]["label"],
            "shape": "record-key" if "names seq" in ev else "adjudicated",
            "evidence": ev, "riders": {}})
    for p in tail_passages:
        final.append({
            "telling": p["telling"], "roster": list(p["roster"]),
            "act_name": p["act_name"], "label": p["head"],
            "shape": "filed-tail",
            "evidence": "the Intentionalists' tail census "
                        "(spirit-session8-tail-census.md §2), applied "
                        "as filed",
            "riders": p["riders"]})
    for p in closing_passages:
        final.append({
            "telling": p["telling"], "roster": list(p["roster"]),
            "act_name": p["act_name"], "label": p["head"],
            "shape": "filed-closing",
            "evidence": "the closing census "
                        "(graph/data/closing-census.json), applied "
                        "as composed by this build",
            "riders": p["riders"]})
    computed_sets = {frozenset(x["beat"]["id"] for x in pair): (s, ev)
                     for s, pair, ev in computed}
    filed_sets = {frozenset([p["telling"]] + list(p["roster"]))
                  for p in final
                  if p["shape"] not in ("filed-tail", "filed-closing")}
    agreed = [{"beats": sorted(s),
               "containment": computed_sets[s][1].get("containment")}
              for s in sorted(computed_sets, key=sorted)
              if s in filed_sets]
    filed_only = []
    for s in sorted(filed_sets - set(computed_sets), key=sorted):
        ids = sorted(s)
        figures = {}
        if len(ids) == 2 and all(i in rec_of for i in ids):
            a, c = rec_of[ids[0]], rec_of[ids[1]]
            inter = len(a["toks"] & c["toks"])
            denom = min(len(a["toks"]), len(c["toks"])) or 1
            figures = {
                "containment": round(inter / denom, 2),
                "delta_s": (abs((a["t"] - c["t"]).total_seconds())
                            if a["t"] and c["t"] else None),
                "homes": [a["home"], c["home"]],
                "senders": [a["sender"], c["sender"]]}
        filed_only.append({
            "beats": ids, "build_figures": figures,
            "reason": "the filed census denominates this set under "
                      "its key (ii) — multi-address transmissions "
                      "adjudicated by act identity; the build's "
                      "computed key does not reach it (shape A "
                      "requires a sender-home record; this act's "
                      "records stand in addressees' home chats, a "
                      "multi-address fan with no sender-home record "
                      "in the ledger). The filed denomination "
                      "governs; the disagreement is printed, not "
                      "absorbed."})
    computed_only = []
    for s, (shape, ev) in computed_sets.items():
        if s not in filed_sets:
            ids = sorted(s, key=lambda i: order[i])
            computed_only.append({"beats": ids, "shape": shape})
            final.append({
                "telling": ids[0], "roster": ids[1:],
                "act_name": None, "label": by_id[ids[0]]["label"],
                "shape": "computed-" + shape,
                "evidence": ev, "riders": {}})
    final.sort(key=lambda p: order[p["telling"]])

    # --- the composition: roster memberships vacated --------------
    vacated = {}
    affected = {"run": set(), "fam": set(), "proc": set(),
                "stretch": set()}
    for p in final:
        for bid in p["roster"]:
            got = []
            for d, kind in ((proc_by_id, "proc"), (run_by_id, "run"),
                            (fam_by_id, "fam"),
                            (stretch_by_id, "stretch")):
                if bid in d:
                    v = d.pop(bid)
                    got.append({"kind": kind, "id": v[0],
                                "label": v[1] if len(v) > 1 else None})
                    affected[kind].add(v[0])
            vacated[bid] = got
    for d, cens, key in ((run_by_id, run_census, "run"),
                         (fam_by_id, fam_census, "fam")):
        for oid in affected[key]:
            if oid not in cens:
                continue
            rest = [bid for bid, v in sorted(
                d.items(), key=lambda kv: order[kv[0]])
                if v[0] == oid]
            if not rest:
                del cens[oid]
                continue
            cens[oid]["members"] = len(rest)
            cens[oid]["first"] = rest[0]
            cens[oid]["last"] = rest[-1]
            cens[oid]["span_s"] = _e4_span_s(rest, win_of)
            for slot, bid in enumerate(rest):
                v = d[bid]
                d[bid] = (v[0], v[1], slot, len(rest), cens[oid]["span_s"])
    for oid in affected["proc"]:
        if oid in proc_census:
            rest = [bid for bid, v in proc_by_id.items() if v[0] == oid]
            if not rest:
                del proc_census[oid]
            else:
                proc_census[oid]["members"] = len(rest)
    for oid in affected["stretch"]:
        if oid in stretch_census:
            rest = [bid for bid, v in stretch_by_id.items()
                    if v[0] == oid]
            e = stretch_census[oid]
            e["members"] = len(rest)
            if rest:
                e["first"] = rest[0]
                e["last"] = rest[-1]
                e["span_s"] = _e4_span_s(rest, win_of)
    vacated_check = []
    for bid, desc in (filed.get("vacated_memberships") or {}).items():
        want = ("procession" if "procession" in desc else
                "family" if "family" in desc else
                "run" if "run" in desc else
                "none" if desc.startswith("none") else "?")
        gotk = [g["kind"] for g in vacated.get(bid, [])]
        got = ("procession" if "proc" in gotk else
               "family" if "fam" in gotk else
               "run" if "run" in gotk else "none")
        vacated_check.append({"beat": bid, "filed": want, "built": got,
                              "agrees": want == got})

    # --- the census entries ---------------------------------------
    census = {}
    telling_by_id = {}
    roster_ids = set()
    for k, p in enumerate(final, 1):
        pid = f"dup-{k:02d}"
        members = sorted([p["telling"]] + list(p["roster"]),
                         key=lambda i: order[i])
        roster = []
        for bid in p["roster"]:
            cit = by_id[bid].get("citation") or {}
            roster.append({"beat": bid, "address": cit.get("loc"),
                           "anchor": cit.get("anchor"),
                           "file": cit.get("file"),
                           "rider": p["riders"].get(bid)})
            roster_ids.add(bid)
        census[pid] = {
            "act": p["label"], "label": p["label"],
            "act_name": p["act_name"], "telling": p["telling"],
            "shape": p["shape"], "evidence": p["evidence"],
            "members": len(members), "first": members[0],
            "last": members[-1],
            "span_s": _e4_span_s(members, win_of) or 0.0,
            "roster": roster}
        telling_by_id[p["telling"]] = pid
    meta = {
        "normalization": [
            "N1 the carriage clause \"(duplicate carriage of seq N "
            "…)\" — transmission metadata on the label's face",
            "N2 a leading attribution naming this record's sender "
            "(the name as the record's citation loc gives it, or "
            "the sender's seat name), where the label carries one",
            "N3 routing clauses naming the transmission itself — "
            "\"(sent | routed | carried | delivered) to <address "
            "list>\" up to the clause's end",
            "N4 case, punctuation, and whitespace",
            "the act's own verbs, objects, figures, and clauses are "
            "never within the normalization's reach; the substance "
            "signature is the normalized label's content tokens "
            "(words and numerals of length > 1) less the clerical "
            "stoplist: " + ", ".join(sorted(CLERICAL_STOP))],
        "legs": {
            "A": "A1 same sender (loc sender, seat-normalized); A2 "
                 "complementary homes (one record in the sender's "
                 "home chat, one in the home chat of the seat its "
                 "own loc names as addressee); A3 the same attested "
                 "instant (both second-precision, timestamps "
                 "identical); A4 substance containment >= 0.60",
            "B": "B1 the carriage clause's seq equals the mate's "
                 "citation line exactly; B2 same sender, same loc, "
                 "same attested instant; B3 different home chats of "
                 "the same addressee seat"},
        "examined": len(recs),
        "reconciliation": {
            "agreed": agreed, "filed_only": filed_only,
            "computed_only": computed_only,
            "vacated_check": vacated_check},
        "not_taken": not_taken,
        "vacated": vacated}
    return census, meta, telling_by_id, roster_ids

# ---------------------------------------------------------------------
# PAIR 39 (§2) — THE FRACTURE FOOTER'S SCOPED PRESENCE: a fracture's
# stretches are denominated here, in the derivation, from the
# fracture's own record — the maximal run of the fracture's register
# bounded by its own story events (pair 26's law, the pair-38
# settlement's form). A fracture's register beats are its turns: its
# detonation, and every beat whose label cites the fracture by its
# denominated key (a state change, a citation, or a weighing of the
# fracture). Stretches: the HOME stretch runs from the detonation to
# the fracture's last turn in its home session (for the glosses
# schism, the First Convening's close, where it was left open — the
# denomination the Intentionalists filed by beat identity in the
# tail census, spirit-session8-tail-census.md §3); each cluster of
# turns standing outside the home
# stretch (consecutive turns at most TURN_CLUSTER_GAP derived beats
# apart) denominates its own stretch, bounded by its first and last
# turns. A settlement — a beat denominating the fracture's settlement
# by name, the shell's fracture test — would end the footer's office
# at its card; none stands in this ledger for either fracture, and
# the census prints that. The scoping is read off this census, never
# off card distance.

TURN_CLUSTER_GAP = 12
FRACTURE_DEFS = [
    {"detonation": "s1-b2-021", "name": "the glosses schism",
     "dissent": "the Temporalists", "key": "glosses",
     "register": lambda label: re.search(r"glosses schism", label, re.I)
     is not None},
    {"detonation": "s7-b3-004", "name": "Session 7's two schisms",
     "dissent": None, "key": "§6.1",
     "register": lambda label: "§6.1" in label},
]

def denominate_fractures(beats):
    order = {b["id"]: i for i, b in enumerate(beats)}
    byid = {b["id"]: b for b in beats}
    census = {}
    for fd in FRACTURE_DEFS:
        det = fd["detonation"]
        di = order[det]
        turns = [det] + [b["id"] for b in beats
                         if b["id"] != det and fd["register"](b["label"])]
        turns.sort(key=lambda i: order[i])
        settle = None
        for b in beats[di + 1:]:
            lab = b["label"]
            if (fd["key"] in lab
                    and re.search(r"settle|withdraw|dissent.*withdrawn|"
                                  r"closes", lab, re.I)
                    and not re.search(r"left open", lab, re.I)):
                settle = b["id"]
                break
        sess = byid[det]["sess"]
        # the home stretch runs from the detonation to the
        # fracture's LAST TURN in its home session — the maximal
        # run of its register, bounded by its own story events
        # (for the glosses schism: the First Convening's close,
        # s1-b3-003, where it was left open — the denomination the
        # Intentionalists filed in the tail census, by beat
        # identity; the derivation's rule and the filing agree)
        home_last = max(order[t] for t in turns
                        if byid[t]["sess"] == sess)
        stretches = [{
            "first": det, "last": beats[home_last]["id"], "kind": "home",
            "turns": [t for t in turns if order[t] <= home_last],
            "bounds": f"bounded by the detonation ({det}) and the "
                      f"fracture's last turn in its home session "
                      f"({beats[home_last]['id']}) — the run of its "
                      "register, bounded by its own story events"}]
        outside = [t for t in turns if order[t] > home_last]
        cluster = []
        for t in outside + [None]:
            if t is not None and (not cluster
                                  or order[t] - order[cluster[-1]]
                                  <= TURN_CLUSTER_GAP):
                cluster.append(t)
                continue
            if cluster:
                stretches.append({
                    "first": cluster[0], "last": cluster[-1],
                    "kind": "turns", "turns": list(cluster),
                    "bounds": "bounded by its first and last turns "
                              f"({cluster[0]} → {cluster[-1]}) — the "
                              "spans where its turns live"})
            cluster = [t] if t is not None else []
        census[det] = {"name": fd["name"], "dissent": fd["dissent"],
                       "key": fd["key"], "detonation": det,
                       "turns": turns, "settlement": settle,
                       "stretches": stretches}
    note = (
        "The fracture footer's scope (pair 39, under the pair-38 "
        "settlement §2): the footer stands only inside a fracture's "
        "denominated stretches or at its turns — full at a stretch's "
        "head, on jump-entry, and at any turn; compact inside a "
        "stretch after its head; absent between them, not compact. "
        "The Mystics' closure caution, carried on the build's face: "
        "the footer's absence never reads as the fracture's closure — "
        "each fracture stands open on the record, in the chapter "
        "apparatus and wherever the film states its open fractures, "
        "whether or not a card wears the footer. Neither fracture "
        "stands settled in this ledger; no settlement turn ends the "
        "footer's office.")
    return census, note

def parse_closing_record():
    """Read the closing record — the certification, the grievance
    rounds' outcome, and the closing loop's outcome, as filed by
    the Holy Office and carried verbatim at
    graph/data/closing-record/ — and extract every figure the
    closing sequence is generated from. The parse is strict: a
    figure the sequence requires that is not on the record's face
    fails the build loudly, so the sequence can never carry a
    number the record does not. Change the record and the
    sequence changes; that is the Author's amendment (2026-12-14
    13:14 CST) executed as code."""
    cert = (CLOSING_RECORD_DIR / "certification.md").read_text(
        encoding="utf-8")
    outcome = (CLOSING_RECORD_DIR / "closing-outcome.md").read_text(
        encoding="utf-8")
    griev = (CLOSING_RECORD_DIR / "grievance-outcome.md").read_text(
        encoding="utf-8")

    def need(pattern, text, what, flags=0):
        m = re.search(pattern, text, flags)
        if not m:
            raise SystemExit(
                f"closing record parse failed: {what} not found — "
                "the closing sequence derives from the record's "
                "face, and the face has changed shape")
        return m

    rec = {}
    rec["head"] = need(r"HEAD \*\*([0-9a-f]+)\*\*", cert,
                       "the certified HEAD").group(1)
    rec["cert_beats"] = need(r"\*\*([\d,]+) beats denominated\*\*",
                             cert, "the certification's record "
                             "count").group(1)
    need(r"\*\*five of five, the engagement bar holding at every "
         r"stop", cert, "pair 42's five of five")
    cap = need(r"capture set on \w+, certified: ([\d,]+) steps "
               r"\(([^)]+)\), presented coverage exact, ([\d,]+) "
               r"tellings, zero page errors; the correspondence "
               r"re-run in tour order, (\d+) mismatches", cert,
               "the capture set's certified figures")
    rec["capture_steps"] = cap.group(1)
    rec["capture_per_stop"] = cap.group(2)
    rec["capture_tellings"] = cap.group(3)
    rec["capture_mismatches"] = cap.group(4)
    net = need(r"The build's net on \w+: ([\d,]+) checks, (\d+) "
               r"violations; the stepped-read witness (\d+); the "
               r"frame-face check (\d+); drift clean", cert,
               "the build's net figures")
    rec["net_checks"], rec["net_violations"] = net.group(1), net.group(2)
    rec["net_stepped"], rec["net_frameface"] = net.group(3), net.group(4)
    sweep = need(r"(\d+) double-quoted spans, \*\*the closing "
                 r"documents' quotations only\*\* — (\d+) verified "
                 r"/ (\d+) citation-only \([^)]*\) / (\d+) defects",
                 cert, "the quotation sweep's figures at its span")
    rec["sweep_spans"] = sweep.group(1)
    rec["sweep_verified"] = sweep.group(2)
    rec["sweep_citation"] = sweep.group(3)
    rec["sweep_defects"] = sweep.group(4)
    rec["book2"] = need(r"\*\*BOOK II: ([^*]+)\*\*", cert,
                        "Book Two's title").group(1)
    tiers = need(r"the Communal Gospel ×(\d+); Lessons of Record "
                 r"\(([^)]+)\); Lost Wisdom \(([^)]+)\)", cert,
                 "the canonization's tiers as tallied")
    rec["tier_gospel"] = tiers.group(1)
    rec["tier_lessons"] = tiers.group(2)
    rec["tier_lost"] = tiers.group(3)
    need(r"THE AUTHOR'S QUESTIONS", cert, "the Author's Questions")
    need(r"Its tier stands unassigned", cert,
         "the Questions' tier standing unassigned")
    acct = need(r"the courier's (\d+) fired pairs; the "
                r"re-witnessed total (\d+)", cert,
                "the accounting's witnessed counts")
    rec["acct_fired"], rec["acct_total"] = acct.group(1), acct.group(2)
    need(r"witnessed by all ten seats", cert,
         "the accounting witnessed by all ten seats")
    need(r"the keeper's first count executed over it", cert,
         "the keeper's first count")
    need(r"no finding stands outstanding", cert,
         "no finding outstanding")
    need(r"Stage 5 executed and complete in both components", cert,
         "Stage 5's completion")
    need(r"Stage 6 — the certified artefact", cert, "Stage 6")
    need(r"Act U's verification clause discharged", cert,
         "Act U's discharge")
    need(r"fifteen frames", cert, "Set 3's fifteen frames")
    need(r"concurrence entire, no defect, no contest", cert,
         "Set 3's review")
    need(r"her approval of Session 8's results being what the "
         r"trailer waits on", cert, "the trailer's wait")
    gt = need(r"sustain (\d+) · against (\d+) — of (\d+) votes "
              r"cast, (\d+) abstentions, (\d+) eligible seats",
              griev, "the grievance vote's tally")
    rec["grievance_tally"] = {
        "sustain": gt.group(1), "against": gt.group(2),
        "cast": gt.group(3), "abstentions": gt.group(4),
        "seats": gt.group(5)}
    disps = re.findall(r"^(\d)\. \*\*(.+?)\*\*: (.+)$", griev,
                       flags=re.M)
    if len(disps) != 6:
        raise SystemExit(
            "closing record parse failed: the grievance outcome "
            f"carries {len(disps)} dispositions, not six — the "
            "closing sequence derives from the record's face, and "
            "the face has changed shape")
    rec["dispositions"] = [
        {"n": int(n), "head": head,
         "body": re.sub(r"\*\*", "", body).strip()}
        for n, head, body in disps]
    vote = need(r"approve (\d+) · against (\d+) — of (\d+) votes "
                r"cast, (\d+) abstentions, (\d+) eligible seats — "
                r"(\d+)% of votes cast, against the closing "
                r"threshold of (\d+)% of votes cast", outcome,
                "the closing loop's vote, printed with its base")
    rec["vote"] = {"approve": vote.group(1),
                   "against": vote.group(2), "cast": vote.group(3),
                   "abstentions": vote.group(4),
                   "seats": vote.group(5), "pct": vote.group(6),
                   "threshold": vote.group(7)}
    exc = need(r"summed to ([\d,]+) against its headline ([\d,]+)",
               outcome, "the cured defect's figures")
    rec["exception_low"], rec["exception_high"] = exc.group(1), exc.group(2)
    need(r"\*\*Dissents on the ballots: none\.\*\*", outcome,
         "the dissents' absence")
    rec["inputs"] = [
        {"file": "graph/data/closing-record/certification.md",
         "as_filed": "office-session8-certification.md — THE "
                     "CERTIFICATION, Session 8's closing record, "
                     "filed 2026-12-15 ~09:46 CST by the Holy Office"},
        {"file": "graph/data/closing-record/grievance-outcome.md",
         "as_filed": "office-session8-grievance-outcome.md — THE "
                     "GRIEVANCE ROUNDS, THE VOTE'S OUTCOME, filed "
                     "2026-12-15 ~09:42 CST by the Holy Office"},
        {"file": "graph/data/closing-record/closing-outcome.md",
         "as_filed": "office-session8-closing-outcome.md — THE "
                     "CLOSING LOOP, THE OUTCOME, filed 2026-12-15 "
                     "~09:49 CST by the Holy Office"},
        {"file": "graph/data/ledger.json (this artefact)",
         "as_filed": "the completed ledger itself — 1,849 beats, "
                     "Session 8 gapless to s8-b5-1155"}]
    return rec


def _closing_excerpt(body, budget):
    """A disposition's obligation text, excerpted from the
    grievance outcome's own words at the record's clause
    boundaries: whole clauses (the record's semicolon and sentence
    boundaries), in order, while they fit the card's measure —
    the derivation's excerpt, stated at its site, as the
    explanation layer's fs() excerpts are stated at theirs. The
    disposition's full text stands in the grievance outcome,
    carried verbatim in this build's inputs."""
    parts = re.split(r"(?<=[.;])\s+", body)
    out = ""
    for p in parts:
        cand = f"{out} {p}" if out else p
        if len(cand) > budget:
            break
        out = cand
    if out and not out.endswith("."):
        out = out.rstrip(";").rstrip() + "."
    return out


def main():
    src = json.loads(SRC.read_text(encoding="utf-8"))
    params = json.loads(PARAMS.read_text(encoding="utf-8"))
    bases = params["bases_s"]
    max_gap = params["max_gap_s"]
    flight_cap = params["flight_cap_s"]
    floor = params.get("narration_floor_s") or 0.0
    registers = params["registers"]
    assert len(registers) == 5, "one register per depth stop (edit §6; Session 8 restatement: five stops)"
    ceiling = bases["monument"] + max_gap
    k = params["curve"]["k_s"]
    assert max_gap < bases["monument"], "MAX_GAP must be < base(monument)"
    assert floor < ceiling, "the floor lives inside the stated maximum"
    def curve(gap_s):
        return max_gap * gap_s / (gap_s + k) if gap_s > 0 else 0.0
    def priced_dwell(b, register, story=True):
        """A beat's printed dwell at one depth stop (seconds), in the
        settlement's order (edit §6): (base(kind) + curve(its own
        gap)) scaled by the cut's register; raised to the narration
        floor when the beat shows a story (edit §3, its domain
        amended by the build response, R2: story-carrying = every
        non-B5 beat and every B5 interaction; a B5 delivery prices
        as traffic, the floor skipped — and STORYLESS names the
        beats the story authority leaves storyless, also untouched);
        plus its flight term (min(flight, cap) when one is carried);
        and never above the ceiling, base(monument) + max_gap, which
        is cut-invariant — where it binds, the cuts converge at the
        maximum."""
        d = (bases[b["kind"]] + curve(b["gap_s"])) * register
        if floor and story and b["id"] not in STORYLESS:
            d = max(d, floor)
        if b["flight_s"] is not None:
            d += min(b["flight_s"], flight_cap)
        return min(d, ceiling)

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

    # --- processions (R1): denominated over the derived order ---------------
    proc_by_id, proc_census = denominate_processions(beats)

    # --- runs (pair 15): denominated by shape over the derived order -------
    run_by_id, run_census = denominate_runs(beats, wins)

    # --- act-shape families (pair 16, route two): denominated at the
    # act's grain over the beats routes one and the processions left
    # undenominated ------------------------------------------------
    taken = set(proc_by_id) | set(run_by_id)
    fam_by_id, fam_census = denominate_families(beats, wins, taken)

    # --- the stretch (pair 26): the gate chapter's clerical register
    # denominated whole, over the derived order --------------------
    stretch_by_id, stretch_event_by_id, stretch_census = \
        denominate_stretch(beats, wins)

    # --- the E4 census (pair 35): the post-freeze span denominated
    # at the frozen span's depth, from the Intentionalists' census;
    # supersedes the standing routes over the span and reconciles
    # over the whole span -----------------------------------------
    e4_accounting = denominate_e4_census(
        beats, wins, proc_by_id, run_by_id, fam_by_id, stretch_by_id,
        proc_census, run_census, fam_census)

    # --- the tail census (pair 39): the successor span denominated
    # entire from the Intentionalists' filed census, applied as
    # filed through the same path the E4 census took --------------
    tail_accounting, tail_passages = denominate_tail_census(
        beats, wins, proc_by_id, run_by_id, fam_by_id, stretch_by_id,
        proc_census, run_census, fam_census)

    # --- the closing census (the closing build): the closing span
    # denominated entire from the closing census, applied through
    # the same path — the ledger completed to the session's last
    # beat, and the tail's open span answered --------------------
    closing_accounting, closing_passages = denominate_closing_census(
        beats, wins, proc_by_id, run_by_id, fam_by_id, stretch_by_id,
        proc_census, run_census, fam_census)

    # --- pair 39: §1 the passages (the filed duplicate census
    # composed with the tail's two, applied as filed; the build's
    # computed sweep as the reconciliation's second read; roster
    # memberships vacated under the filed composition) and §2 the
    # fractures' stretches. The closing build composes the closing
    # census's two passages into the same census of record, as
    # filed-closing -----------------------------------------------
    passages, passage_census, telling_by_id, roster_ids = \
        denominate_passages(
            beats, wins, proc_by_id, run_by_id, fam_by_id,
            stretch_by_id, proc_census, run_census, fam_census,
            stretch_census, tail_passages, closing_passages)
    fractures, fracture_note = denominate_fractures(beats)

    # --- the Record's passage price (pair 18): each denomination's
    # attested span and member count, and the passage share a member
    # prices at stop 4 — the curve over the span divided among the
    # denomination's members, the session-precision convention (the
    # curve at its maximum) where the span is unattested or prices
    # nothing, the ceiling kept. The processions' spans stand on
    # their members' windows, as the runs' and families' do. -------
    proc_members, proc_span = {}, {}
    for i, b in enumerate(beats):
        p = proc_by_id.get(b["id"])
        if p:
            proc_members.setdefault(p[0], []).append(i)
    for rid, idxs in proc_members.items():
        w0, w1 = wins[idxs[0]], wins[idxs[-1]]
        proc_span[rid] = None if (w0 is None or w1 is None) else \
            round(max(0.0, (w1[1] - w0[0]).total_seconds()), 1)

    def record_share(span_s, n):
        total = curve(span_s) if span_s else max_gap
        if total <= 0:
            total = max_gap
        return min(total / n, ceiling)

    for rid, entry in proc_census.items():
        n = entry["members"]
        entry["record_passage"] = {
            "span_s": proc_span.get(rid), "members": n,
            "price_s": round(record_share(proc_span.get(rid), n), 3)}
    for entry in run_census.values():
        entry["record_passage"] = {
            "span_s": entry["span_s"], "members": entry["members"],
            "price_s": round(record_share(entry["span_s"],
                                          entry["members"]), 3)}
    for entry in fam_census.values():
        entry["record_passage"] = {
            "span_s": entry["span_s"], "members": entry["members"],
            "price_s": round(record_share(entry["span_s"],
                                          entry["members"]), 3)}
    for entry in stretch_census.values():
        entry["record_passage"] = {
            "span_s": entry["span_s"], "members": entry["members"],
            "price_s": round(record_share(entry["span_s"],
                                          entry["members"]), 3)}
    for entry in passages.values():
        entry["record_passage"] = {
            "span_s": entry["span_s"], "members": entry["members"],
            "price_s": round(record_share(entry["span_s"],
                                          entry["members"]), 3)}

    # --- derive -------------------------------------------------------------
    out_beats = []
    arc_count = Counter()
    floored_ct = [0] * 5
    capped_ct = [0] * 5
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
        proc = proc_by_id.get(b["id"])
        run = run_by_id.get(b["id"])
        fam = fam_by_id.get(b["id"])
        stretch = stretch_by_id.get(b["id"])
        # pair 39: no dup field is stamped on the beat — the shell
        # reads the passages from the census, so the frozen beats
        # stand byte-identical; a telling member prices under the
        # standing laws, and a roster member's price is inert (it
        # presents nowhere; the durations count it as unpresented).
        rec = recess_of(b)
        out_beats.append({
            "id": b["id"], "sess": b["sess"], "stage": b["stage"], "class": b["cls"],
            "kind": kind_of(b), "t": b["t"], "t_precision": b["t_precision"],
            "t_bracket": b["t_bracket"], "gap_s": gap_s, "gap_bounds": gap_bounds,
            "gap_derived": gap_derived, "label": b["label"], "ctxLabel": ctx_label(b),
            "introduces": b["introduces"], "flows": flows, "halo": b["halo"],
            "flight_s": b.get("flight_s"), "grain": grain_of(b),
            "custody": b.get("custody", "artefact-native"),
            "procession": proc[0] if proc else None,
            "seat": proc[1] if proc else None,
            "proc_label": proc[2] if proc else None,
            "run": run[0] if run else None,
            "run_label": run[1] if run else None,
            "run_slot": run[2] if run else None,
            "run_size": run[3] if run else 0,
            "run_span_s": run[4] if run else None,
            "family": fam[0] if fam else None,
            "family_label": fam[1] if fam else None,
            "family_slot": fam[2] if fam else None,
            "family_size": fam[3] if fam else 0,
            "family_span_s": fam[4] if fam else None,
            "stretch": stretch[0] if stretch else None,
            "stretch_label": stretch[1] if stretch else None,
            "stretch_event": b["id"] in stretch_event_by_id,
            "recess": rec is not None,
            "recess_window": rec["id"] if rec else None,
        })
        # the floor's amended domain (R2): story-carrying = every
        # non-B5 beat, and B5 interactions; B5 deliveries are traffic.
        # Pair 15 extends the domain by shape at the Record: a
        # non-distinguished run member prices as traffic at stop 4 —
        # it shows a transmission of its run, not a story. Pair 16
        # extends it the same way to route two's families: a family
        # member shows one seat's performance of its act, not a
        # story of its own. Pair 18 completes the shape at the
        # Record: procession members stand in the same domain —
        # every denominated member's stop-4 price is its
        # denomination's passage price (below), never the floor.
        story = b["cls"] != "B5" or b["role"] == "interaction"
        def story_at(d):
            return story and not (d == 4 and (run is not None or
                                              fam is not None or
                                              proc is not None or
                                              stretch is not None))
        dwells = [priced_dwell(out_beats[-1], registers[d], story_at(d))
                  for d in range(5)]
        # the Record's passage price (pair 18): a denominated member
        # presents at stop 4 priced as its denomination's passage —
        # the curve over the denomination's attested span divided
        # among its members, the floor skipped, the ceiling kept;
        # where a beat holds both a run and a procession membership
        # the run governs, as below the Record. Undenominated beats
        # keep their stop-4 prices whole.
        rec_price = None
        if stretch is not None:
            # the stretch governs its members' Record price (pair
            # 26): the widest denomination, and the one this round
            # adds — pair 18's lever applied to the stretch
            s_entry = stretch_census[stretch[0]]
            rec_price = record_share(s_entry["span_s"],
                                     s_entry["members"])
        elif run is not None:
            rec_price = record_share(run[4], run[3])
        elif fam is not None:
            rec_price = record_share(fam[4], fam[3])
        elif proc is not None:
            rec_price = record_share(proc_span[proc[0]],
                                     len(proc_members[proc[0]]))
        if rec_price is not None:
            dwells[4] = rec_price
        out_beats[-1]["dwell_s"] = round(dwells[1], 3)
        out_beats[-1]["dwell_s_by_stop"] = [round(d, 3) for d in dwells]
        out_beats[-1]["record_price_s"] = \
            round(rec_price, 3) if rec_price is not None else None
        for d in range(5):
            pre = (bases[out_beats[-1]["kind"]] + curve(gap_s)) * registers[d]
            if floor and story_at(d) and b["id"] not in STORYLESS and pre < floor:
                floored_ct[d] += 1
            pre_full = max(pre, floor) if (floor and story_at(d)
                                           and b["id"] not in STORYLESS) else pre
            if b.get("flight_s") is not None:
                pre_full += min(b["flight_s"], flight_cap)
            if pre_full > ceiling:
                capped_ct[d] += 1

    # --- durations per depth stop -------------------------------------------
    def grain(b):
        return b["grain"]
    # the flight term (edit §3): a beat whose carried flight exceeds the
    # cap is a flight defect, named here — a renderer's defect to
    # shorten, not a price to raise; its price carries the capped term.
    flight_defects = [b for b in out_beats
                      if b["flight_s"] is not None and b["flight_s"] > flight_cap]
    durations = []
    for depth in range(5):
        total, span_gap, presented = 0.0, 0.0, 0
        for b in out_beats:
            # pair 39 (§1): a passage's roster member presents
            # nowhere — it stands on its telling member's face as
            # roster — so it counts as unpresented at every stop,
            # its gap elapsing in the span like any hidden beat's
            if grain(b) <= depth and b["id"] not in roster_ids:
                if presented:
                    # the hidden span since the last presented beat elapses
                    total += curve(span_gap)
                # else: the span before the first presented beat was cut
                # from the screen entire (the Editors' edit) — the printed
                # figure prices the tour as screened, so it does not stand
                span_gap = 0.0
                total += b["dwell_s_by_stop"][depth]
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

    # --- THE CLOSING SEQUENCE (the closing build) -------------------
    # The playback's closing sequence, generated data-driven from
    # the completed closing record (the Author's amendment,
    # 2026-12-14 13:14 CST: the closing animations are data-driven
    # from the closing record so the Office can close it out
    # documentarily). Every figure and disposition below is parsed
    # from the record files by parse_closing_record() — change the
    # record and the sequence changes; a figure the record does
    # not carry fails the build. The cards are priced under the
    # standing law by the derivation's own priced_dwell (kind base
    # + curve(0), the registers, the narration floor — they show a
    # story — the ceiling), carry the card measure whole (asserted
    # here, as the correspondence net will verify on the page),
    # and stand after the record's last beat in the shell's ledger
    # (buildLedger appends LEDGER_CLOSING there; the session pages
    # never reach the append, as their scope stands). Their dwell
    # folds into the printed durations below the loop, denominated
    # per stop in closing_sequence and on the artefact's face
    # (closing_note) — the printed figure prices the tour as
    # screened, closing sequence included.
    _crec = parse_closing_record()
    _v, _g = _crec["vote"], _crec["grievance_tally"]
    _total_beats = len(out_beats)
    _CTX = "Session 8 · The Close"
    _cards = []

    def _card(kind, grain, label, ctx, text, sess=8, stage=5,
              time=8):
        if len(text) > 420:
            raise SystemExit(
                f"closing sequence: card '{label}' carries "
                f"{len(text)} chars over the card measure (420) — "
                "the derivation composes within the measure or "
                "the card does not stand")
        _cards.append({"kind": kind, "grain": grain, "label": label,
                       "ctxLabel": ctx, "text": text, "sess": sess,
                       "stage": stage, "time": time})

    _card("stage", 0, "Session 8 — The Considerations: the "
          "session closes", _CTX,
          f"The closing record stands filed and the ledger stands "
          f"complete at {_total_beats} beats — Session 8 gapless "
          f"to s8-b5-1155. The certification stands on the form "
          f"at {_crec['head']}; the grievance rounds are complete, "
          f"their six dispositions carried; the closing loop has "
          f"voted. What follows is the close itself, generated "
          f"from the closing record.")
    _card("standard", 1, "The certification — the form and its "
          "witness", _CTX,
          f"The form certified stands at HEAD {_crec['head']} on "
          f"session8-build, on a record of {_crec['cert_beats']} "
          f"beats denominated at its filing. Its witness is "
          f"denominated by its unit: section-wise proving across "
          f"pairs 32–41, and pair 42, the full-form review on the "
          f"Author's order — five of five, the engagement bar "
          f"holding at every stop, on fresh eyes at every section.")
    _card("standard", 2, "The claim ledger — corroborated", _CTX,
          f"Corroborated, by mechanical witness: the capture set "
          f"certified — {_crec['capture_steps']} steps "
          f"({_crec['capture_per_stop']}), presented coverage "
          f"exact, {_crec['capture_tellings']} tellings, zero page "
          f"errors; the correspondence re-run in tour order, "
          f"{_crec['capture_mismatches']} mismatches. The build's "
          f"net: {_crec['net_checks']} checks, "
          f"{_crec['net_violations']} violations; the stepped-read "
          f"witness {_crec['net_stepped']}; the frame-face check "
          f"{_crec['net_frameface']}; drift clean.")
    _card("standard", 2, "The claim ledger — judged, and "
          "untested", _CTX,
          "Judged, denominated as verdicts: pair 42's five "
          "sections, five of five on fresh eyes; the closing "
          "witness set unanimous on its three questions, its "
          "exhibit verdict a verdict, not a corroboration. "
          "Untested: motion at full speed, untested by design; "
          "the session pages' tours, outside the capture set's "
          "scope; the cold whole-film sitting — absent, a form "
          "never run, and no further sitting owed.")
    _card("standard", 2, "The canon as it stands at this "
          "closing", _CTX,
          f"Book One stands as canonized, with the Addendum, a "
          f"ruling whole. BOOK II: {_crec['book2']} — the "
          f"Considerations, four articles — carries THE QUOTATION "
          f"MARKS as Doctrine: single quotes paraphrase, double "
          f"quotes precise recreation. THE AUTHOR'S QUESTIONS "
          f"stands as Doctrine, its tier unassigned. The tiers "
          f"as tallied: the Communal Gospel ×{_crec['tier_gospel']}; "
          f"Lessons of Record ({_crec['tier_lessons']}); Lost "
          f"Wisdom ({_crec['tier_lost']}).")
    _card("standard", 3, "The quotation sweep, cited at its "
          "span", _CTX,
          f"Wherever the closing cites the quotation sweep, its "
          f"span prints beside its number: {_crec['sweep_spans']} "
          f"double-quoted spans, the closing documents' "
          f"quotations only — {_crec['sweep_verified']} verified / "
          f"{_crec['sweep_citation']} citation-only / "
          f"{_crec['sweep_defects']} defects. The film's fidelity "
          f"is cited to its own instruments, never to the "
          f"sweep's figures.")
    _card("standard", 3, "The Article IV accounting, at its "
          "witnessed face", _CTX,
          f"The accounting stands as the Office's filed account, "
          f"subject to the audit: witnessed by all ten seats, "
          f"every contest cured or answered on its face; the "
          f"keeper's first count executed over it — no finding "
          f"stands outstanding. Its counts as witnessed: the "
          f"courier's {_crec['acct_fired']} fired pairs; the "
          f"re-witnessed total {_crec['acct_total']}.")
    _card("standard", 3, "The restructuring — Goal 2, complete",
          _CTX,
          "The restructuring stands complete in every stage: "
          "Stage 5 executed and complete in both components, the "
          "yield set verified, its cures landed as denominated "
          "amendments; Stage 6 — the certified artefact — cited "
          "at its amended face, every contest a denomination "
          "sustained and cured on the face, Act U's verification "
          "clause discharged.")
    for _d in _crec["dispositions"]:
        _prefix = (f"Carried — sustain {_g['sustain']} · against "
                   f"{_g['against']}, of {_g['cast']} votes cast, "
                   f"{_g['abstentions']} abstentions, {_g['seats']} "
                   f"eligible seats. ")
        _card("standard", 2,
              f"Disposition {_d['n']} — {_d['head']}", _CTX,
              _prefix + _closing_excerpt(_d["body"],
                                         420 - len(_prefix)))
    _card("monument", 0, "The closing loop — the session is "
          "approved", _CTX,
          f"The session is APPROVED — approve {_v['approve']} · "
          f"against {_v['against']}, of {_v['cast']} votes cast, "
          f"{_v['abstentions']} abstentions, {_v['seats']} "
          f"eligible seats: {_v['pct']}% of votes cast against "
          f"the closing threshold of {_v['threshold']}% of votes "
          f"cast. Two exceptions stood denominated on the "
          f"ballots, one defect — the certification's head "
          f"parenthesis, {_crec['exception_low']} against its "
          f"headline {_crec['exception_high']} — cured in the "
          f"loop's own course. Dissents: none.")
    _card("stage", 0, "The Complete Canon — the current complete "
          "canon, with Session 8 closed and its record complete",
          "The Canon",
          f"After the Eighth Covening: the Considerations stand "
          f"in the canon as BOOK II: {_crec['book2']}; the "
          f"playback stands rebuilt, its form certified, its "
          f"closing sequence generated from the closing record; "
          f"the churches stand restructured. The record stands "
          f"complete at {_total_beats} beats. The session's "
          f"results go to the Author as one finished artefact — "
          f"her approval of them is what the trailer waits on.",
          sess=0, stage=0, time=8)
    for _i, _c in enumerate(_cards):
        _c["id"] = f"closing-{_i + 1:02d}"
        _pb = {"id": _c["id"], "kind": _c["kind"], "gap_s": 0.0,
               "flight_s": None}
        _c["dwellsMs"] = [round(priced_dwell(_pb, registers[d],
                                             True) * 1000)
                          for d in range(5)]
    closing_sequence = {
        "inputs": _crec["inputs"],
        "cards": [{"id": c["id"], "sess": c["sess"],
                   "stage": c["stage"], "time": c["time"],
                   "kind": c["kind"], "grain": c["grain"],
                   "label": c["label"], "ctxLabel": c["ctxLabel"],
                   "text": c["text"], "dwellsMs": c["dwellsMs"]}
                  for c in _cards],
        "presented_by_stop": [
            sum(1 for c in _cards if c["grain"] <= d)
            for d in range(5)],
        "duration_by_stop": [
            round(sum(c["dwellsMs"][d] for c in _cards
                      if c["grain"] <= d) / 1000, 3)
            for d in range(5)],
    }
    for d in range(5):
        durations[d]["closing_presented"] = \
            closing_sequence["presented_by_stop"][d]
        durations[d]["closing_duration_s"] = \
            closing_sequence["duration_by_stop"][d]
        durations[d]["duration_s"] = round(
            durations[d]["duration_s"]
            + closing_sequence["duration_by_stop"][d], 3)

    latest = max((w[1] for w in wins if w), default=None)
    # THE DISCHARGE TEST'S DISPOSITION (pair 22), printed from the
    # census it produced: derived (a discharge family stands, with
    # its key, size, and delta), or enumerated (the fallback's
    # family, marked as enumeration on its entry), or — not lawful
    # under the weighing, and printed so if it ever stands — the
    # form unreached.
    discharge_note = "THE DISCHARGE TEST (pair 22): no discharge " \
                     "family stands in this artefact's census."
    for fid, entry in fam_census.items():
        if entry["act"] == "discharge" and \
                entry["reference"].startswith("Question"):
            if entry.get("enumerated"):
                discharge_note = (
                    "THE DISCHARGE TEST (pair 22): the derivation's "
                    "extended tests did not reach the Question 7 "
                    "discharge receipts as a family, so they stand "
                    f"denominated by route-two ENUMERATION as {fid} "
                    f"({entry['members']} members under the key "
                    f"({entry['reference']}, discharge)), enumerated "
                    "as enumeration on the family's face — the form "
                    "is denominated either way, never left for a "
                    "sitter to discover.")
            else:
                discharge_note = (
                    "THE DISCHARGE TEST (pair 22): DERIVED. The "
                    "Question 7 discharge receipts denominate as "
                    f"{fid} — {entry['members']} members under the "
                    f"key ({entry['reference']}, discharge), the "
                    "act's own key — with a delta of "
                    f"{entry['delta']} against pair 16's stated "
                    "class: pair 16's answer act swept the receipt "
                    "form in whole, and the discharge test "
                    "separates it. The receipts' full company under "
                    "pair 16's class numbered the family's members "
                    "plus the performances the test leaves to the "
                    "answer act; an answer company falling below "
                    "the size denominates nothing, and its beats "
                    "present individually.")
            break
    # THE STRETCH'S DISPOSITION (pair 26), printed from the census it
    # produced: the denomination, its span and count, its events
    # standing inside it, and its two registers — so the price and
    # the census speak of the stretch the reader experiences, not
    # only of the runs inside it.
    if stretch_census:
        s_entry = next(iter(stretch_census.values()))
        s_events = "; ".join(
            f"{ev['beat']} ({'a verdict that changed standing' if ev['kind'] == 'verdict' else 'a correction'})"
            for ev in s_entry["events"])
        stretch_note = (
            "THE STRETCH (pair 26 — the penumbra, denominated as "
            "experienced): the gate chapter's clerical stretch "
            "denominates whole as stretch-01 — "
            f"{s_entry['members']} members and "
            f"{len(s_entry['events'])} events over an attested span "
            f"of {s_entry['span_s']} s, from {s_entry['first']} to "
            f"{s_entry['last']}. The stretch is the maximal run of "
            "Session 7's Build chapter's clerical register between "
            "story events (a monument or an Author act bounds it "
            "and stands outside it); the arbitration monument "
            "s7-b3-007 is its near bound. Its events stand inside "
            "it at full weight and full price, never members: "
            f"{s_events}. Every other beat of the run is a member, "
            "wherever it stands in the order — adjacency is a "
            "presentation fact, never a membership claim, and no "
            "member is thereby declared a member of the gate cycle "
            "or of any run or family it does not already belong to. "
            "At the Web the stretch takes the composite treatment "
            "(chapter-scale passage-frames under pair 22's bounds "
            "and pair 26's step law, its events standing "
            "individually inside its span); at the Record it takes "
            "price only — every member prices at the stretch's "
            "passage rate (the curve over its attested span divided "
            "among its members; see its record_passage), the floor "
            "skipped, the ceiling kept, presentation beat by beat, "
            "whole, in order — and where a member also holds a run, "
            "family, or procession membership, the stretch governs "
            "its Record price. Its face denominates its contents' "
            "shape (gate): the span of commits it covers and the "
            "verdict sequence its extracted events gathered.")
    else:
        stretch_note = "THE STRETCH (pair 26): no stretch stands " \
                       "in this artefact's census."
    # THE EXTENDED LEDGER (pair 30, Act 1): the frozen count, the
    # post-freeze span's count, and the tellings at the freeze,
    # read from the derived order itself so the artefact's face
    # cannot drift from its census.
    span_ct = sum(1 for b in out_beats
                  if b["sess"] == 8 and b["stage"] == 5
                  and _e4_num(b["id"]) <= 774)
    tail_ct = sum(1 for b in out_beats
                  if b["sess"] == 8 and b["stage"] == 5
                  and 775 <= _e4_num(b["id"]) <= 972)
    closing_ct = sum(1 for b in out_beats
                     if b["sess"] == 8 and b["stage"] == 5
                     and _e4_num(b["id"]) >= 973)
    frozen_ct = len(out_beats) - span_ct - tail_ct - closing_ct
    tellings = durations[4]["presented"] + 7
    e4_note = (
        "THE EXTENDED LEDGER (pair 30, Act 1 — the Author's "
        "corrected denomination model, 2026-12-15 02:22 CST: "
        "\"The closing only covers up to the final build. "
        "Everything between the start and the final build that "
        "gets approved has to be accounted for.\"): the "
        "post-freeze span is denominated inside this build, "
        "before its verification ran over the extended ledger. "
        "The span runs from the ledger's freeze (2026-12-14 "
        "15:24 CST; the frozen 881, Session 8's slice ending at "
        "s8-b5-187, the distribution) to this build: the Relay's "
        "E4 derivation (build/recovery/"
        "e4-derivation-additions.json) carries 585 beats, "
        "s8-b5-188 → s8-b5-772, at full granularity from the "
        "transcripts — the deliberation rounds and their builds, "
        "the proving passes, the recesses and their lifts, Goal "
        "2's settlement, the Author's acts, and the session's "
        "machinery — denominated here by the standing routes "
        "under the Intentionalists' governing instrument "
        "(spirit-session8-continuation-denomination.md), every "
        "beat class B5, stage 5 (Session 8's build-and-closing "
        "stage, mirroring Session 7's). The open tail is beaten "
        "on arrival: pair 30's weighing record (s8-b5-773) and "
        "the final build's dispatch (s8-b5-774). The span "
        f"freezes at this build at {span_ct} beats; the ledger "
        f"whole stands at {len(out_beats)} beats ({frozen_ct} "
        f"frozen + {span_ct} span + the successor tail's {tail_ct} "
        f"+ the closing span's {closing_ct} — see tail_note and "
        f"closing_note), and tellings at the freeze "
        f"read {tellings} (the Record's presented count plus "
        "the page's seven reader separators) — the 888 of the "
        "earlier heads was the count of the ledger as then "
        "built, and no build after this one quotes it. THE ONE "
        "OPEN ACT, NAMED: the final build's own landing is not "
        "beaten in the ledger it lands — a derivation does not "
        "cite itself. It enters the span when it lands, beaten "
        "by the Relay on arrival; the closing extension covers "
        "only what follows the final build.")
    _e4 = e4_accounting
    e4_note += (
        " PAIR 35 — THE SPAN DENOMINATED AT DEPTH (pair 34's "
        "weighing; the rotation lot: the First Church leading, "
        "the Intentionalists building): pair 32's pass found the "
        "span's thin denomination wanting — the Story broke "
        "inside it, in the Build chapter, at the freeze restated "
        "five times standing ungrouped at the flat floor — and "
        "this build denominates the span from the "
        "Intentionalists' census (spirit-session8-e4-census.md), "
        "at the frozen span's depth: "
        f"{_e4['objects']['processions']['count']} processions "
        f"({_e4['objects']['processions']['members']} beats — the "
        "rounds in two movements, their openings and their "
        "positions), "
        f"{_e4['objects']['families']['count']} restatement "
        f"families by route two ({_e4['objects']['families']['members']} "
        "beats, under the state-change guard), "
        f"{_e4['objects']['runs']['count']} runs by route one "
        f"({_e4['objects']['runs']['members']} beats), and "
        f"{_e4['distinctions']} distinctions standing at full "
        "weight — every one of the span's "
        f"{_e4['span']['beats']} beats accounted exactly once "
        "(the reconciliation and its defects, if any, stand in "
        "e4_census). NO STRETCHES: the census's eyeball found "
        "the span's register never runs unbroken at stretch "
        "scale, and the finding is printed, not manufactured "
        "around. THE YIELD: the ledger's denominated share "
        f"stands at {_e4['yield']['denominated_after']} of "
        f"{_e4['yield']['of']} (from "
        f"{_e4['yield']['denominated_before']}); the span's own "
        f"share is {_e4['yield']['span_denominated_after']} of "
        f"{_e4['yield']['span_of']} denominated as members, the "
        "rest standing at full weight. THE OPEN TAIL, NAMED: "
        "pair 34's round and this build's dispatch and landing "
        "are beaten on arrival by the Relay; a derivation does "
        "not cite itself.")
    # PAIR 39 — §1 stated on the artefact's face: the passages, the
    # composition, the acceptance case's disposition, the
    # reconciliation, the normalization's scope, and the tellings.
    _acc = next((pid for pid, p in passages.items()
                 if {p["telling"]} | {r["beat"] for r in p["roster"]}
                 == {"s8-b5-668", "s8-b5-669"}), None)
    _dup_members = sum(p["members"] for p in passages.values())
    _roster_ct = sum(len(p["roster"]) for p in passages.values())
    _span_fall = sum(len(p["roster"]) for p in passages.values()
                     if p["shape"] not in ("filed-tail",
                                           "filed-closing"))
    _tail_fall = sum(len(p["roster"]) for p in passages.values()
                     if p["shape"] == "filed-tail")
    _closing_fall = sum(len(p["roster"]) for p in passages.values()
                        if p["shape"] == "filed-closing")
    passage_tellings = tellings
    _pre_tellings = tellings + _roster_ct
    _acc_cont = next((a["containment"]
                      for a in passage_census["reconciliation"]["agreed"]
                      if set(a["beats"]) == {"s8-b5-668", "s8-b5-669"}),
                     None)
    _rec = passage_census["reconciliation"]
    passage_note = (
        "THE PASSAGE DENOMINATION (pair 39, under the pair-38 "
        "settlement §1): the deliveries of one act denominate as a "
        "passage — a family under route two whose key is the act "
        "itself, membership exact identity of the act after a "
        "denominated normalization, computed, never resemblance "
        "judged. The census of record is the Intentionalists' filed "
        "duplicate census over the post-freeze span composed with "
        "the tail census's two passages, applied as filed, and — "
        "the closing build — the closing census's two passages, "
        "applied as composed; the "
        "build's own computed sweep (the complementary-homes key, "
        "shapes A and B) runs as the reconciliation's second read. "
        f"This build's census finds {len(passages)} duplicate "
        f"passages over {_dup_members} deliveries in the whole "
        "ledger. THE ACCEPTANCE CASE: the Editors' figure "
        "correction (1286.6 s screened tenure, 921.7 s printed "
        "derivation duration) stands denominated as one duplicate "
        f"passage ({_acc}: s8-b5-668 telling, s8-b5-669 roster — "
        "the sender-home and addressee-home records of one send, "
        "the same attested instant, substance containment "
        f"{_acc_cont} over the normalized signatures; pair 38's "
        "acceptance case, checked in this census before any "
        "sitting). THE COMPOSITION, as filed: the telling member "
        "keeps every standing membership and the act tells from "
        "it at every cut; a roster member's standing memberships "
        "are vacated in favour of its roster standing — it appears "
        "in the ledger exactly once, as the passage's roster entry "
        "on the telling member's face (its beat, its address, its "
        "transcript anchor; in the tail's collation passage, its "
        "rider denominated verbatim on the roster entry). THE "
        "RECONCILIATION: the computed sweep agrees with the filed "
        f"census on {len(_rec['agreed'])} passages; "
        f"{len(_rec['filed_only'])} filed passage(s) the computed "
        "key does not reach (the Author's rotation correction, "
        "s8-b5-765 + s8-b5-766 — a multi-address fan adjudicated "
        "by act identity under the filed key (ii), its records "
        "standing in addressees' home chats where shape A "
        "requires a sender-home record) — printed in "
        "passage_census as a named gap, the filed denomination "
        f"governing; computed-only passages: "
        f"{len(_rec['computed_only'])}. THE NORMALIZATION'S "
        "SCOPE, printed per §1: "
        + "; ".join(passage_census["normalization"]) + ". "
        "Restatements in other words are not members — they "
        "denominate under routes one and two, and the sweep's "
        "failures stand in the census's not-taken candidates with "
        "their figures. TELLINGS: before the passage law the "
        f"Record's count reads {_pre_tellings} (every presented "
        "beat plus the page's seven reader separators); the act "
        "tells once — roster deliveries "
        f"({_roster_ct}: {_span_fall} over the post-freeze span, "
        f"as the duplicate census states; {_tail_fall} over the "
        f"tail, as the tail census states; {_closing_fall} over "
        "the closing span, as the closing census states) stand "
        "as roster, a "
        "denomination, not a telling — so tellings at this build "
        f"read {passage_tellings}. The derivation does not "
        "change: every transmission remains a beat, and every "
        "delivery beat stands accounted exactly once — as a "
        "telling, in a roster, or standing individually — which "
        "is what keeps the reconciliation auditable.")
    _ta = tail_accounting
    tail_note = (
        "THE SUCCESSOR TAIL (pair 39): the Relay's tail derivation "
        "(build/recovery/tail-derivation-additions.json: "
        f"{tail_ct} beats, s8-b5-775 → s8-b5-972) merged into the "
        "ledger by the E4 path — a verbatim append to the source "
        "— and denominated entire from the Intentionalists' tail "
        "census, applied as filed: "
        f"{_ta['objects']['processions']['count']} processions "
        f"({_ta['objects']['processions']['members']} beats), "
        f"{_ta['objects']['families']['count']} families "
        f"({_ta['objects']['families']['members']}), "
        f"{_ta['objects']['runs']['count']} runs "
        f"({_ta['objects']['runs']['members']}), "
        f"{_ta['objects']['passages']['count']} duplicate passages "
        f"({_ta['objects']['passages']['members']} deliveries), "
        f"{_ta['distinctions']} distinctions — {tail_ct} of "
        f"{tail_ct} accounted exactly once (the reconciliation "
        "and its defects, if any, stand in tail_census). THE "
        "CARRY-FORWARD, NAMED: pair 36's own priced half had not "
        "landed when the span closed and denominates in the next "
        "span (the Relay's face; the tail census §2 records it) — "
        "not chased in this build. THE OPEN TAIL, NAMED: the "
        "successor span (pair 39's own round onward) is not yet "
        "derived; it is beaten on arrival by the Relay — a "
        "derivation does not cite itself, and this build's own "
        "landing is not beaten in the ledger it lands.")
    _ca = closing_accounting
    _cs = closing_sequence
    _dur_before = [round(d["duration_s"] - d["closing_duration_s"], 3)
                   for d in durations]
    closing_note = (
        "THE CLOSING (the closing build — the Holy Office's call, "
        "2026-12-15; the Author's amendment, 2026-12-14 13:14 CST: "
        "the closing animations are data-driven from the closing "
        "record so the Office can close it out documentarily). "
        "THE LEDGER, COMPLETED: the Relay's closing extension "
        "derivation (build/recovery/closing-extension-additions.json: "
        "68 beats, s8-b5-973 → s8-b5-1040) and the Relay's final "
        "segment derivation (build/recovery/final-segment-"
        "additions.json: 115 beats, s8-b5-1041 → s8-b5-1155) merged "
        "into the ledger by the E4 path — verbatim appends to the "
        "source, every beat carrying its citation — so Session 8 "
        f"runs gapless s8-b5-001 → s8-b5-1155 and the ledger whole "
        f"stands at {len(out_beats)} beats ({frozen_ct} frozen + "
        f"{span_ct} post-freeze span + {tail_ct} successor tail + "
        f"{closing_ct} closing span). The beats b9fa390's artefact "
        "carries stand byte-identical in this one — verified by "
        "full diff of the 1,666 against the frozen artefact at "
        "the build, not sampled — and tail_note's open tail (the "
        "successor span, pair 39's own round onward) stands "
        "derived and denominated here, its named state answered. "
        "THE CLOSING CENSUS: the span denominated entire through "
        "the E4/tail path from the closing census (build/recovery/"
        "census_closing.py; graph/data/closing-census.json): "
        f"{_ca['objects']['processions']['count']} processions "
        f"({_ca['objects']['processions']['members']} beats — the "
        "processing's filings, the grievance round's statements, "
        "the deliberation's cases, the two witnessing rounds' "
        "filings, the two votes' ballots, the departures), "
        f"{_ca['objects']['passages']['count']} duplicate passages "
        f"({_ca['objects']['passages']['members']} deliveries — "
        "the processing opened seat by seat, and the grievance "
        "rounds opened on the seats and the Street, its tenth "
        "delivery standing in the final segment), "
        f"{_ca['objects']['families']['count']} families and "
        f"{_ca['objects']['runs']['count']} runs (the census's "
        "eyeball found the span's rounds in the round form and "
        "its series standing as single acts; no family or run is "
        f"manufactured), and {_ca['distinctions']} distinctions "
        f"standing at full weight — {closing_ct} of {closing_ct} "
        "accounted exactly once (the reconciliation and its "
        "defects, if any, stand in closing_census). THE MOVED "
        "INTERMEDIATES, NAMED: the standing routes reach further "
        "over the completed ledger before any census runs — "
        "closing-span rounds complete companies the earlier "
        "ledger left unreached — so two printed before/after "
        "counts move, and the movement is denominated here rather "
        "than drift silently: the E4 census's denominated-before "
        "reads 418 (pair 35 printed 417; its after and its span "
        "figures stand), and the tail census's whole-ledger "
        "before/after read 870 / 960 (pair 39 printed 816 / 908; "
        "its span figures, its objects, and its yield's "
        "denominator stand, the denominator still reading the "
        "ledger as it stood at the tail's freeze). Every census's "
        "own accounted figures, and every one of the 1,666 beats, "
        "stand unchanged. THE SPAN'S "
        "TWO BASES, NAMED: the closing extension stands "
        "denominated per-beat by the Intentionalists as filed "
        "(spirit-session8-closing-extension-denomination-pass.md; "
        "68 of 68, kinds filing 45 · session-act 15 · author-act "
        "4 · direction-entry 2 · execution 1 · interaction 1, all "
        "standing), its objects adjudicated from that pass's "
        "shape account; THE FINAL SEGMENT'S DENOMINATION BY THE "
        "INTENTIONALISTS HAD NOT LANDED when this census was "
        "taken — the staging tree checked at the census and again "
        "at this build (no spirit-session8-final-segment file "
        "stands) — so the final segment denominates by the "
        "standing routes in this build, its objects adjudicated "
        "from the Relay's final-segment derivation (§3) and the "
        "beats' own faces; if their denomination lands, it "
        "reconciles against this census as the extension's "
        "reconciled against the Relay's. Pair 36's priced half, "
        "carried forward on the tail census's face, stands "
        "DISCHARGED in this span (s8-b5-985, the Temporalists' "
        "verification half on the pair-38 successor). THE "
        "CLOSING SEQUENCE: generated by this derivation from the "
        "completed closing record — the certification "
        "(office-session8-certification.md), the grievance "
        "rounds' outcome (office-session8-grievance-outcome.md), "
        "and the closing loop's outcome (office-session8-closing-"
        "outcome.md), carried verbatim at graph/data/closing-"
        "record/ and parsed at build time by "
        "parse_closing_record(), which fails the build on any "
        "figure it requires and does not find — no narration is "
        "hand-typed into the shell; the shell appends the emitted "
        "cards (LEDGER_CLOSING) after the record's last beat, "
        "after the explanation layer has run, so their texts "
        "stand as the derivation composed them. Its form: "
        f"{len(_cs['cards'])} cards — the session's seal; the "
        "certification's head and claim ledger (corroborated; "
        "judged and untested); the canon as it stands; the "
        "sweep at its span; the accounting at its witnessed "
        "face; the restructuring complete; the six grievance "
        "dispositions, each carrying its tally printed with its "
        "base and its obligation's opening clauses excerpted "
        "whole at the record's clause boundaries (the full texts "
        "stand in the grievance outcome, an input of this "
        "build); the closing loop's passage as a monument — "
        f"approve {_crec['vote']['approve']} · against "
        f"{_crec['vote']['against']}, of {_crec['vote']['cast']} "
        f"votes cast, {_crec['vote']['abstentions']} abstentions, "
        f"{_crec['vote']['seats']} eligible seats, "
        f"{_crec['vote']['pct']}% of votes cast against the "
        f"threshold of {_crec['vote']['threshold']}% — and the "
        "final canon chapter, its text generated from the "
        "record, sealing Session 8 as the earlier chapters seal "
        "theirs. It plays at the end of each cut's tour as that "
        "cut's ending, priced under the standing law (kind base "
        "+ curve(0); the registers; the narration floor; the "
        f"ceiling): presented per stop "
        f"{_cs['presented_by_stop'][0]} / "
        f"{_cs['presented_by_stop'][1]} / "
        f"{_cs['presented_by_stop'][2]} / "
        f"{_cs['presented_by_stop'][3]} / "
        f"{_cs['presented_by_stop'][4]} of its "
        f"{len(_cs['cards'])} cards — the Record carries it "
        "whole. DURATIONS, BEFORE AND AFTER (the printed figure "
        "prices the tour as screened, the closing sequence's "
        "dwell folded in, denominated per stop as "
        "closing_presented / closing_duration_s in "
        "durations_per_depth): "
        + "; ".join(
            f"stop {d}: {_dur_before[d]} s → "
            f"{durations[d]['duration_s']} s "
            f"(+{_cs['duration_by_stop'][d]} s of closing)"
            for d in range(5))
        + ". The seven reader separators' text in durations_note "
        "stands as printed — the closing sequence is the record's "
        "own ending, not furniture, and its cards are not "
        "separators. The session pages do not carry the "
        "sequence: their scope stands as the capture set's did "
        "(the main graph only), and their tours end at their own "
        "last beats. THE GAPS, NAMED EXACTLY: (1) the grievance "
        "outcome's own filing carries no beat — no transcript "
        "attestation stands in either chat for the Office's "
        "collation message (the Relay's final-segment derivation "
        "§5) — so the sequence's grievance cards derive from the "
        "outcome file itself, never from a beat, and no beat is "
        "invented for it; (2) the Intentionalists' final-segment "
        "denomination, absent as named above; (3) this build's "
        "own landing is not beaten in the ledger it lands — a "
        "derivation does not cite itself — and enters on arrival, "
        "as every build's has; (4) the second recess (2026-12-15 "
        "02:11–02:17 CST) still carries no window of record — no "
        "window is manufactured in this build, and the gap "
        "stands as pair 30 named it. No ledger span could not be "
        "sourced: both closing files stood complete on disk, "
        "gapless and collision-free against the 1,666.")
    artefact = {
        "provenance": {
            "spec": "temporalists-session7-ledger-spec.md (amended)",
            "coverage": "Sessions 0-7 complete; Session 8 carried through the "
                        "final build — the post-freeze span denominated "
                        "inside this build under the Author's correction "
                        "(see e4_note). The ledger whole: the frozen 881 "
                        "(the artefact-native 259 + the recovery's 349 + "
                        "the desk-scrape's 130 + Session 8's continuation "
                        f"143) + the post-freeze span's {span_ct} + "
                        f"the successor tail's {tail_ct} + the closing "
                        f"span's {closing_ct} = "
                        f"{len(out_beats)} beats, custody denominated on "
                        "every recovered beat's face",
            "coverage_statement": "graph/data/ledger-coverage.md",
            "coverage_extension": "relay-session8-e4-derivation.md",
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
                  "narration_floor_s": floor, "registers": registers,
                  "max_total_dwell_s": ceiling},
        "durations_per_depth": durations,
        "processions": proc_census,
        "runs": run_census,
        "families": fam_census,
        "stretches": stretch_census,
        "stretch_note": stretch_note,
        "discharge_note": discharge_note,
        "e4_note": e4_note,
        "e4_census": e4_accounting,
        "passages": passages,
        "passage_census": passage_census,
        "passage_note": passage_note,
        "tail_census": tail_accounting,
        "tail_note": tail_note,
        "closing_census": closing_accounting,
        "closing_note": closing_note,
        "closing_sequence": closing_sequence,
        "fractures": fractures,
        "fracture_note": fracture_note,
        "family_note": "The act-shape families (pair 16 — denomination "
                    "route two; pair 18 — the extraction generalized): "
                    "the derivation denominates by shape at the coarsest "
                    "grain true of every member. Route one (the runs) "
                    "denominates at the label template's grain; a family "
                    "whose members perform one act in permuted clauses "
                    "escapes the template — no single word-order covers "
                    "them — so route two denominates at the act's "
                    "grain. Pair 16 stated one act class (the answer "
                    "act); pair 18 generalizes the extraction under the "
                    "pair-18 weighing's disciplines: reference first, "
                    "verb second, the tests conjunctive and face-bound, "
                    "the census printing each family's derived key and "
                    "its DELTA (its members pair 16's stated class did "
                    "not catch) so the eyeball weighs exactly the new "
                    "claims. A family's key is (session, context, act, "
                    "reference), extracted from the beat's own face: "
                    "the GOVERNING REFERENCE is a noun phrase headed by "
                    "one of the record's governed-object nouns "
                    "(question, notice, specification, summons, packet, "
                    "filing, draft, addendum, text, plan, paper, "
                    "review, ballot, ledger, canon, book, procedure, "
                    "layout, office, gate, tally, collation), in its "
                    "stated surface forms ('Question N' outright, the "
                    "ordinal form, the determiner phrase, or the "
                    "possessor of a part phrase — an act on a named "
                    "part of a governed object is an act on the "
                    "object; a phrase keyed to a clerical event of the "
                    "object, its re-run or its direction, keys "
                    "nothing); owners that are seats are dropped, and "
                    "descriptive modifiers (the held specification, "
                    "the corrected summons) are no part of a "
                    "reference's identity. The ACT is the clause's "
                    "clerical completion verb governing the reference "
                    "— as its subject, its direct object, or its "
                    "governed phrase — in verb position only (a form "
                    "standing as an adjective inside a noun phrase, "
                    "'the settled text', is no verb), joined to the "
                    "event noun the verb moves where the clause gives "
                    "one as its subject or object (an amendment "
                    "entered, a settlement entered). A question "
                    "carries its act: any completion verb governing a "
                    "question denominates the answer act. A nominal "
                    "performance — a clause leading with an event noun "
                    "governing a reference, no verb spoken — keys to "
                    "the verbal company of its reference performing "
                    "that event noun, where exactly one such company "
                    "stands. COMPANY RESOLUTION: within one (session, "
                    "context, act, head) the reference's forms resolve "
                    "within their owner — an owner's unmodified forms "
                    "attach to its one modified form (the short form "
                    "names the owner's object, the fuller form names "
                    "which); where two modified forms of one owner "
                    "compete, the group splits by form and the "
                    "unmarked forms attach to none (a reference "
                    "is not guessed). A family is a company — the "
                    "round form: its members differ in seat; a single "
                    "seat's repeated receipts, differing in their "
                    "objects, are a series, not a round, and "
                    "denominate nothing under route two. A company whose reference is an "
                    "owner alone merges into the company that owner "
                    "owns, where exactly one stands. Companies claim "
                    "their beats in order of size, then of first "
                    "standing; a claimed beat is not claimed again. "
                    "THE AMENDMENT-BREAK RULE rides unchanged: a "
                    "family's stretch breaks at any distinguished beat "
                    "that amends its governing reference — a "
                    "distinguished beat (route one's set) whose label "
                    "names the reference (its owner and head, its "
                    "modifier and head, or the reference outright; "
                    "for the answer act, also its governing frame — "
                    "the settled text, the settling read, §IX) — "
                    "before an amendment one act, after it a second, "
                    "denominated separately if it too reaches four; "
                    "over-merge misstates the record, under-merge "
                    "merely leaves a run uncompressed, so the break "
                    "is the bound. Route two considers only beats "
                    "routes one and the processions left undenominated "
                    "and adopts the processions' correspondence "
                    "exclusion (a chase, a verified-status note, one "
                    "of main's own deliveries); distinctions are never "
                    "members. Each member carries family, family_label "
                    "(the act denominated in plain words), family_slot "
                    "(its varying part, for the passage strip), "
                    "family_size and family_span_s (the family's "
                    "attested span, as the runs carry theirs). A "
                    "family passages at stops 0–3, and at the Record "
                    "its members present individually priced as a "
                    "passage under the denomination's full-weight "
                    "framing (floor_note). The census stands in this "
                    "artefact as families, each entry carrying its "
                    "key and its delta, so the denomination can be "
                    "audited against the labels themselves. "
                    "THE DISCHARGE ACT (pair 22): a question "
                    "performance carrying the discharge test's marks "
                    "denominates the DISCHARGE act — the answer in "
                    "its receipt form — under its own key, (Question "
                    "N, discharge). The test's three marks, each "
                    "face-bound: a discharge verb in the label, or "
                    "'closes' governing an answer; the custody or "
                    "settling read standing received; the standing "
                    "clause ('nothing in … moves' — the family's "
                    "own membership test in its members' own words, "
                    "the Intentionalists' clause, adopted by the "
                    "pair-22 weighing as the act's test). Pair 16's "
                    "stated class swept the receipt form into the "
                    "answer act (its FAM_ACT_RE names the discharge "
                    "verbs); the discharge family's delta against "
                    "that class is therefore its whole company, and "
                    "prints on its census entry. The test's "
                    "disposition on this artefact stands in "
                    "discharge_note.",
        "run_note": "The runs (pair 15 — the successor to R1): compression "
                    "denominated by SHAPE itself, on the response proving "
                    "pass's law — any maximal run of same-shape beats "
                    "presented at uniform weight breaks attention. A "
                    "beat's label template slots its variable parts "
                    "(seat names; quoted spans; parentheticals, struck "
                    "whole; file names; beat identifiers; issue and "
                    "section references; numerals) and a stated set of "
                    "clerical canonicalizations unifies the record's "
                    "receipt formulae; a run is a chain of >=4 "
                    "non-distinguished beats in one session sharing one "
                    "template, chain links separated by at most six "
                    "intervening beats — so the run spans the "
                    "distinguished beats inside its stretch, which "
                    "present individually at every stop. Distinguished "
                    "beats are never members: Author acts (B1), "
                    "monuments, the schism-typed beats, and "
                    "correction-typed beats (the record's acted shapes "
                    "— false starts, withdrawals, replacements). "
                    "Canonization-class is read as the adoption-typed "
                    "monuments among the B4s, which the monument rule "
                    "holds out; a B4 event beat may be a member. Stage "
                    "announcements (B3, role transition) share no "
                    "literal template — their labels name the round, "
                    "never the shape — so they denominate structurally, "
                    "by session. Each member carries run, run_label "
                    "(the template rendered readable), run_slot (its "
                    "varying part, for the passage strip), run_size and "
                    "run_span_s (the run's attested span: its last "
                    "member's window end less its first member's window "
                    "start, or null where an endpoint carries no "
                    "attested instant). At stops 0–3 the shell elapses "
                    "members as passages inside the run's framing, "
                    "priced as the procession passages price — the "
                    "curve over the run's attested span, divided among "
                    "its members at the stop (the session-precision "
                    "convention where the span is unattested: the "
                    "curve at its maximum); where a beat is both a "
                    "procession member and a run member, the run "
                    "governs its passage and the procession keeps its "
                    "strip denomination only for members not in a run. "
                    "At the Record every member presents individually, "
                    "priced as a passage on the same terms (pair 18; "
                    "see floor_note). The census stands in "
                    "this artefact as runs, so the denomination can be "
                    "audited against the labels themselves. "
                    "THE GATE CYCLE (pair 22): Session 7's build "
                    "chapter carries a gate re-run cycle — the gate "
                    "re-run against each new HEAD in turn — which "
                    "denominates structurally, like the stage "
                    "announcements: its entries are one seat's "
                    "receipts (route two's company rule cannot reach "
                    "a series) and its labels vary in form (no "
                    "template covers them). Its test is stated at "
                    "the cycle's head in the derivation: a member "
                    "names a gate run without a standing-changing "
                    "verdict; a verdict that changes the standing of "
                    "what it judges — a PASS, defects struck, a "
                    "finding confounded or upheld, a strike "
                    "standing, a withdrawal, a calibration that "
                    "reproduced the specimen — EXTRACTS its beat, "
                    "which presents individually at every stop and "
                    "never joins the cycle's passages or frames. "
                    "The cycle's census entry carries its "
                    "differences on its face (gate): the span of "
                    "commits it covers and the verdict sequence it "
                    "gathered, each extracted beat's verdict "
                    "denominated from its label.",
        "recess_windows": RECESS_WINDOWS,
        "recess_note": "The recess denomination (the Author's direction, "
                       "2026-12-14 19:00 CST — the recess treatment): a "
                       "beat whose attested window falls wholly inside a "
                       "recess window of record carries recess: true and "
                       "its window's id; the windows stand in this "
                       "artefact as recess_windows, each with its ruling "
                       "and its working seats (the seats that did not "
                       "stand down — the trigger-owning churches, whose "
                       "verification and landing work the recess waited "
                       "on). Session-precision beats carry no attested "
                       "instant and are never denominated. On the "
                       "frozen 881 the count stood at zero, by the "
                       "record's own times: the frozen ledger's beats "
                       "end 2026-12-14 13:19:12 CST and the Session 8 "
                       "recess window opens 17:43 CST. On THIS "
                       "artefact — the extended ledger — the span "
                       "carries the recess's own course (the "
                       "trigger-owning churches' verification and "
                       "landing work the recess waited on, and the "
                       "stand-downs around it), and "
                       f"{sum(1 for b in out_beats if b.get('recess'))} "
                       "beats are denominated inside the window, "
                       "inherited from the same rule; no beat is "
                       "invented to fill the window.",
        "durations_note": "Printed durations price the tour as screened. Each "
                          "depth's figure includes the page's seven reader "
                          "separators (the canon chapters) at the stage base "
                          f"({bases['stage']} s each, {7 * bases['stage']} s per "
                          "tour): the page presents them at every depth, but "
                          "they are the reader's furniture, not the record's "
                          "acts, and the ledger's count does not include them. "
                          "The attested silence before the first presented beat "
                          "at each depth — cut from the screen entire by the "
                          "edit — stands in no printed figure. "
                          "The printed figures price the selection "
                          "UN-COMPRESSED (the build response, R1): at stops "
                          "0–3 the tour compresses each denominated "
                          "procession's members into a passage priced by "
                          "the curve over the round's attested span — the "
                          "record attests these rounds at session "
                          "precision, so the curve stands at its maximum, "
                          "divided among the round's members — and the "
                          "screened tour at those stops runs shorter than "
                          "the printed figure by the compressed members' "
                          "dwells, less the passages' prices; the Record "
                          "(stop 4) presents "
                          "every member and its figure stands as screened. "
                          "The runs (pair 15) compress the same way at "
                          "stops 0–3 — a passage priced by the curve over "
                          "the run's attested span, divided among its "
                          "members at the stop — and at the Record every "
                          "run member presents individually priced as a "
                          "passage on the same terms (pair 18: the curve "
                          "over the run's attested span divided among "
                          "its members at the Record, the floor skipped, "
                          "the ceiling kept; floor_note), so the Record's "
                          "figure stands as screened at those prices. "
                          "The act-shape families (pair 16, route two; "
                          "pair 18, generalized) compress the same way "
                          "again — a passage priced by the curve over "
                          "the family's attested span, divided among "
                          "its members at the stop — and at the Record "
                          "every family member presents individually "
                          "priced as a passage on the same terms, as do "
                          "the processions' members (pair 18: every "
                          "denominated member at the Record prices as "
                          "its denomination's passage; undenominated "
                          "beats keep their stop-4 prices whole). "
                          "THE COMPOSITE FRAME (pair 22): at the Record, "
                          "and at the Web for the gate cycle alone, the "
                          "shell presents a denominated passage's members "
                          "TOGETHER in one composite frame under the "
                          "pair-22 weighing's conditions — the telling "
                          "law senior in text and in price (a member "
                          "whose text cannot stand whole at the frame's "
                          "measure does not join; the frame's price is "
                          "the passage's shared price, never below the "
                          "time its printed texts take to read at the "
                          "shell's stated rate, so the screened durations "
                          "at those stops run LONGER than the figures "
                          "printed here, which price the members' "
                          "individual presentations); distinctions never "
                          "join a frame, and no undenominated member "
                          "composites. The printed figures stand as the "
                          "per-beat prices; the frame's arithmetic is "
                          "the shell's, denominated on the frame's face.",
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
        "floor_note": "The narration floor (edit §3, settled on the "
                      "depth-2 screening's evidence: story cards exposed "
                      "for 0.41–0.9 s — the telling priced below the "
                      "reading floor): a presented beat that shows a "
                      f"story prices at least {floor} s — dwell = "
                      "max(base(kind) + curve(gap) + flight term, "
                      f"{floor} s) — at every depth; beats showing no "
                      "story are untouched. THE FLOOR'S DOMAIN, AMENDED "
                      "(the build response, R2, on the Beatists' landing "
                      "test — ten cold sittings, ten ATTENTION BROKE, "
                      "the Web and the Record breaking as COMPRESSED "
                      "BORE in bookkeeping stretches where deliveries "
                      "stood floored at story prices): story-carrying "
                      "is denominated by class and role — every non-B5 "
                      "beat, and every B5 interaction (a conversation "
                      "is a story). A B5 delivery shows no story: it "
                      "is a transmission, priced as traffic — "
                      "(base(kind) + curve(gap)) at the cut's register, "
                      "the floor skipped, the ceiling still applied. "
                      "The floor lives inside the "
                      "stated maximum (2.2 < 7.7) and moves no other "
                      "price. Each beat's floored dwell is printed in "
                      "this artefact per cut as dwell_s_by_stop, with "
                      "dwell_s carrying the reference cut's figure; "
                      "the printed durations re-derive from those "
                      "dwells, the page prices from the same printed "
                      "values, and the screening instrument's "
                      "expectation reads the printed dwell with no "
                      "model term of its own for the floor. The "
                      "page's explanation layer is the story authority: "
                      "the derivation's storyless set stands EMPTY, "
                      "verified by the full narration scan of the built "
                      "page (every presented beat at grain 3 carries a "
                      "story under the page's own truth test — the same "
                      "test the story card stands on). A beat a future "
                      "scan names storyless is entered in the "
                      "derivation's STORYLESS set by identity, and the "
                      "floor leaves it untouched, as the edit states. "
                      "THE FLOOR'S DOMAIN, EXTENDED BY SHAPE (pair 15): "
                      "at the Record (stop 4) a non-distinguished member "
                      "of a denominated run prices as traffic regardless "
                      "of class — (base(kind) + curve(gap)) at the "
                      "Record's register, the floor skipped, the ceiling "
                      "still applied — because a clerical run member "
                      "shows a transmission of its run, not a story. "
                      "Distinguished beats (Author acts, monuments, the "
                      "schism- and correction-typed beats) are never "
                      "run members and keep their prices at every stop; "
                      "at stops 0–3 a run member's printed dwell is "
                      "unchanged — the compression there is the tour's "
                      "passage, not a price. THE FLOOR'S DOMAIN, "
                      "EXTENDED BY ACT (pair 16): at the Record a "
                      "non-distinguished member of an act-shape family "
                      "(route two) prices as traffic on the same terms "
                      "— a family member shows one seat's performance "
                      "of the family's act, not a story of its own. "
                      "THE RECORD'S PASSAGE PRICE (pair 18, the "
                      "weighing's settlement): the pair-15 and pair-16 "
                      "extensions above are SUPERSEDED at the Record "
                      "for denominated members. At stop 4 every "
                      "denominated member — of a run (route one), of "
                      "an act-shape family (route two), or of a "
                      "procession — PRESENTS individually, whole text, "
                      "in order, under its denomination's full-weight "
                      "framing, but PRICES as a passage: its stop-4 "
                      "dwell is the curve over its denomination's "
                      "attested span divided among the denomination's "
                      "members (the session-precision convention — the "
                      "curve at its maximum — where the span is "
                      "unattested or prices nothing), the floor "
                      "skipped, the ceiling kept; where a beat holds "
                      "both a run and a procession membership the run "
                      "governs, as below the Record. Undenominated "
                      "beats keep their stop-4 prices whole. The bar "
                      "is the bar at every cut: completeness protects "
                      "presentation — every beat presents — not "
                      "uniformity of price; the same rule that "
                      "compresses the shallower cuts prices the "
                      "deepest, and the exemption reading is not the "
                      "settlement. Every passage price at the Record "
                      "is denominated on this artefact's face: each "
                      "census entry (processions, runs, families) "
                      "carries its record_passage — the attested span, "
                      "the member count, the shared price — and each "
                      "denominated member beat carries its "
                      "record_price_s beside its printed dwells.",
        "register_note": "The cut registers (edit §6, the settlement "
                      "of the withdrawn questions): each depth stop "
                      "is a different cut of the same record, and "
                      "pacing is a property of the cut. A register is "
                      "one multiplier on a beat's (base(kind) + "
                      "curve(gap)), applied in the order register -> "
                      "floor -> flight -> ceiling: the Glance (stop "
                      "0) 0.75, the timeslot cut, tight by "
                      "construction; the Families (stop 1) 1.0, the "
                      "reference cut, whose prices are §3's table "
                      "exactly as landed; the Story (stop 2) 1.0; "
                      "the Web (stop 3) 1.0; the Record (stop 4) "
                      "1.25, the extended edition, "
                      "dwelling. The narration floor, the ceiling "
                      f"({ceiling} s), and the flight cap are "
                      "cut-invariant — promises to the viewer, not "
                      "properties of a cut — and where the ceiling "
                      "binds, the cuts converge at the maximum, by "
                      "design. Each beat's dwell is printed at every "
                      "stop as dwell_s_by_stop; dwell_s carries the "
                      "reference cut's figure (stop 1) for readers "
                      "that join a single dwell by beat identity, and "
                      "the screening instrument's expectation reads "
                      "the printed dwell for the stop its tour runs "
                      "at. The printed durations price each cut from "
                      "its own stop's dwells; the hidden spans "
                      "between presented beats keep the curve's own "
                      "price at every cut, as do the seven reader "
                      "separators at the stage base — the register "
                      "prices beats, and nothing else in the edit "
                      "moves.",
        "beats": out_beats,
    }
    OUT.write_text(json.dumps(artefact, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"derived {len(out_beats)} beats -> {OUT}")
    print("count:", artefact["count"])
    print(f"extended ledger: frozen {frozen_ct} + post-freeze span "
          f"{span_ct} (E4's 585 + its tail's 2, beaten on arrival) + "
          f"successor tail {tail_ct} + closing span {closing_ct} "
          f"= {len(out_beats)} beats; "
          f"tellings under the passage law: {tellings} (the Record's "
          f"presented {durations[4]['presented']} + the page's seven "
          "reader separators); the one open act — this build's own "
          "landing — is named in closing_note, not beaten")
    _e4 = e4_accounting
    print(f"E4 census (pair 35): span {_e4['span']['beats']} beats — "
          f"{_e4['objects']['processions']['count']} processions "
          f"({_e4['objects']['processions']['members']}), "
          f"{_e4['objects']['families']['count']} families "
          f"({_e4['objects']['families']['members']}), "
          f"{_e4['objects']['runs']['count']} runs "
          f"({_e4['objects']['runs']['members']}), "
          f"{_e4['distinctions']} distinctions, no stretches; "
          f"reconciliation defects: {len(_e4['defects'])}"
          + ("" if not _e4['defects'] else f" — {_e4['defects']}"))
    print(f"yield: denominated {_e4['yield']['denominated_before']} -> "
          f"{_e4['yield']['denominated_after']} of {_e4['yield']['of']}; "
          f"the span's share {_e4['yield']['span_denominated_before']} -> "
          f"{_e4['yield']['span_denominated_after']} of "
          f"{_e4['yield']['span_of']}")
    print(f"ACCEPTANCE CASE (pair 39, §1): s8-b5-668 + s8-b5-669 "
          f"denominated as ONE duplicate passage: {_acc} "
          f"(containment {_acc_cont})"
          if _acc else
          "ACCEPTANCE CASE (pair 39, §1): FAILED — s8-b5-668 + "
          "s8-b5-669 not denominated as one passage")
    _ta2 = tail_accounting
    print(f"tail census (pair 39): span {_ta2['span']['beats']} beats — "
          f"{_ta2['objects']['processions']['count']} processions "
          f"({_ta2['objects']['processions']['members']}), "
          f"{_ta2['objects']['families']['count']} families "
          f"({_ta2['objects']['families']['members']}), "
          f"{_ta2['objects']['runs']['count']} runs "
          f"({_ta2['objects']['runs']['members']}), "
          f"{_ta2['objects']['passages']['count']} passages "
          f"({_ta2['objects']['passages']['members']}), "
          f"{_ta2['distinctions']} distinctions; reconciliation "
          f"defects: {len(_ta2['defects'])}"
          + ("" if not _ta2['defects'] else f" — {_ta2['defects']}"))
    _ca2 = closing_accounting
    print(f"closing census (the closing build): span "
          f"{_ca2['span']['beats']} beats — "
          f"{_ca2['objects']['processions']['count']} processions "
          f"({_ca2['objects']['processions']['members']}), "
          f"{_ca2['objects']['families']['count']} families "
          f"({_ca2['objects']['families']['members']}), "
          f"{_ca2['objects']['runs']['count']} runs "
          f"({_ca2['objects']['runs']['members']}), "
          f"{_ca2['objects']['passages']['count']} passages "
          f"({_ca2['objects']['passages']['members']}), "
          f"{_ca2['distinctions']} distinctions; reconciliation "
          f"defects: {len(_ca2['defects'])}"
          + ("" if not _ca2['defects'] else f" — {_ca2['defects']}"))
    print(f"closing sequence (the closing build): "
          f"{len(closing_sequence['cards'])} cards generated from "
          f"the closing record; presented per stop "
          f"{closing_sequence['presented_by_stop']}; durations "
          f"per stop {closing_sequence['duration_by_stop']}")
    print(f"passages (pair 39, §1): {len(passages)} passage(s) over "
          f"{_dup_members} deliveries, {_roster_ct} roster members; "
          f"tellings {_pre_tellings} -> {passage_tellings} "
          f"(falls {_span_fall} over the span, {_tail_fall} over "
          f"the tail, {_closing_fall} over the closing span, as "
          "the filed censuses state)")
    for pid, p in passages.items():
        print(f"  {pid} [{p['shape']}] telling {p['telling']} + "
              f"roster {' + '.join(r['beat'] for r in p['roster'])} "
              f"— {p['act'][:80]}")
    for fo in _rec["filed_only"]:
        print(f"  RECONCILIATION filed-only: {' + '.join(fo['beats'])} "
              f"— build figures {fo['build_figures']}; the filed "
              "denomination governs (named gap, printed)")
    for co in _rec["computed_only"]:
        print(f"  RECONCILIATION computed-only: "
              f"{' + '.join(co['beats'])} [{co['shape']}]")
    for vc in _rec["vacated_check"]:
        print(f"  vacated {vc['beat']}: filed {vc['filed']}, built "
              f"{vc['built']} — agrees: {vc['agrees']}")
    _den_all = (set(proc_by_id) | set(run_by_id) | set(fam_by_id)
                | set(stretch_by_id)
                | {p['telling'] for p in passages.values()}
                | {r['beat'] for p in passages.values()
                   for r in p['roster']})
    print(f"yield (whole ledger, pair 39): denominated "
          f"{len(_den_all)} of {len(out_beats)}")
    for nt in passage_census["not_taken"]:
        print(f"  NOT-TAKEN {nt.get('shape')} "
              f"{' + '.join(nt['beats'])}: {nt['reason']}"
              + (f" (containment {nt['containment']}, "
                 f"delta {nt['delta_s']} s)"
                 if "containment" in nt else ""))
    for det, f in fractures.items():
        print(f"fracture {f['name']} (detonation {det}): turns "
              f"{len(f['turns'])}, settlement {f['settlement']}, "
              f"stretches "
              + "; ".join(f"[{s['first']} → {s['last']} "
                          f"({s['kind']})]" for s in f["stretches"]))
    print("durations:", durations)
    for d in range(5):
        print(f"stop {d} (register {registers[d]}): narration floor {floor} s: "
              f"{floored_ct[d]} beat(s) priced up to the floor; "
              f"{capped_ct[d]} beat(s) at the {ceiling} s ceiling")
    print(f"{len(STORYLESS)} storyless beat(s) untouched by the floor")
    proc_members = sum(1 for b in out_beats if b["procession"])
    print(f"processions (R1): {len(proc_census)} round(s), "
          f"{proc_members} member beat(s) denominated")
    run_members = sum(1 for b in out_beats if b["run"])
    print(f"runs (pair 15): {len(run_census)} run(s), "
          f"{run_members} member beat(s) denominated")
    for rid, c in run_census.items():
        print(f"  {rid}: {c['members']} member(s), session {c['sess']}, "
              f"span_s={c['span_s']} — {c['label']} "
              f"[{c['first']} .. {c['last']}]")
    fam_members = sum(1 for b in out_beats if b["family"])
    print(f"families (pair 16, route two; pair 18, generalized): "
          f"{len(fam_census)} family(ies), "
          f"{fam_members} member beat(s) denominated")
    for fid, c in fam_census.items():
        print(f"  {fid}: {c['members']} member(s), session {c['sess']}, "
              f"{c['ctx']} — key ({c['reference']}, {c['act']}): "
              f"{c['label']} [{c['first']} .. {c['last']}] "
              f"(delta {c['delta']})")
    # the acceptance controls (pair 18, named in advance in the
    # position): the general rule surfaces them or it does not —
    # printed either way, never forced
    def _control(ref_part, act_part):
        hits = [fid for fid, f in fam_census.items()
                if ref_part in f["reference"].lower()
                and act_part in f["act"].lower()]
        return hits[0] if hits else None
    ctl_a = _control("defect notice", "answer")
    ctl_b = _control("specification", "amendment entered")
    print("acceptance controls (pair 18): "
          f"(a) the defect-notice answers: "
          f"{ctl_a if ctl_a else 'ABSENT — the general rule did not surface it'}"
          f"; (b) the amendment announcements: "
          f"{ctl_b if ctl_b else 'ABSENT — the general rule did not surface it'}")
    stretch_members = sum(1 for b in out_beats if b["stretch"])
    stretch_events = sum(1 for b in out_beats if b["stretch_event"])
    print(f"stretches (pair 26): {len(stretch_census)} stretch(es), "
          f"{stretch_members} member beat(s), "
          f"{stretch_events} event beat(s) standing inside")
    for sid, c in stretch_census.items():
        print(f"  {sid}: {c['members']} member(s), "
              f"{len(c['events'])} event(s), session {c['sess']}, "
              f"span_s={c['span_s']} — {c['label']} "
              f"[{c['first']} .. {c['last']}]; events: "
              + ", ".join(ev["beat"] for ev in c["events"]))
    denom_union = {b["id"] for b in out_beats
                   if b["procession"] or b["run"] or b["family"]
                   or b["stretch"]}
    unstated = sum(1 for b in src["beats"]
                   if not b["introduces"] and not b["flows"])
    print(f"denominated in total: {len(denom_union)} of {len(out_beats)} "
          f"beat(s) (processions {proc_members}, runs {run_members}, "
          f"families {fam_members}, stretch {stretch_members}); "
          f"scope-unstated (the manifest's "
          f"axis, introduces ∪ flows empty): {unstated} beat(s)")
    rec_ct = Counter(b["recess_window"] for b in out_beats if b["recess"])
    print(f"recesses: {sum(rec_ct.values())} beat(s) denominated recess "
          f"across {len(RECESS_WINDOWS)} window(s) of record")
    for w in RECESS_WINDOWS:
        print(f"  {w['id']}: {rec_ct.get(w['id'], 0)} beat(s) — "
              f"{w['start']} .. {w['end']}, working seats: "
              f"{', '.join(s['name'] for s in w['working_seats'])}")
    for rid, c in proc_census.items():
        print(f"  {rid}: {c['members']} member(s), {c['seats']} seat(s) — {c['label']}")
    carried = [b["id"] for b in out_beats if b["flight_s"] is not None]
    print(f"flights: {len(carried)} beat(s) carry a flight value; "
          f"{len(flight_defects)} flight defect(s) over the {flight_cap} s cap")
    for b in flight_defects:
        print(f"FLIGHT DEFECT {b['id']}: flight {b['flight_s']} s exceeds "
              f"the {flight_cap} s cap — a renderer's defect to shorten, "
              f"not a price to raise")

if __name__ == "__main__":
    main()
