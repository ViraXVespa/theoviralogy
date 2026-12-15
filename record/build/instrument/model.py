"""Independent model for the Session 7 screening instrument.

Computes expected state sets, presented-beat lists, and pacing arithmetic
from the page's DATA VALUES ONLY (node/edge/ledger records read out of the
page as values). None of the page's visibility, depth, grain, or dwell
functions is called or consulted: the stamp rules, depth-class rule, grain
rule, and pacing law below are re-implemented here from the record's own
definitions (plan SS1-SS3; the page source was read by the specifiers and
the rules are restated in this file's comments so the model can be audited
against the record without running the page's code). The pacing law is the
curve law of the amended instrument specification SS3; its parameters are
NOT restated here — they are read at run time from the artefact that
prints them (graph/data/curve-params.json) and handed to the Model by the
instrument, so a re-priced tour re-prices this model in the same motion.

Denomination of this module's outputs: MODEL (computed, separate path).
"""

# --- record rules, restated -------------------------------------------------
# Canon-time stamps (the page's authoring rules, re-implemented):
#   verse -> intro 0 | relation -> intro 0, amended 5 | sect -> 1
#   crux -> 1, amended 1 | office -> 1, amended 4
#   position -> 2 if fam == "s2" else 1 | id "Lsub" -> 3, amended 4
#   type s6/s6plan -> 6 | everything else -> 2
#   anchors -> ANCHOR_INTRO table; A-GC amended 5, A-CRUX amended 1.
ISTAGE = {"L0": 0, "L1623": 0, "Lgnostic": 1, "Lunm": 2, "Lsub": 3,
          "S6": 1, "S6x": 2, "S6plan": 1}
# Depth classes (plan SS2 / Session 5 settlement): anchor 0, position 2,
# relation 2, everything else 1.
# Grain of a beat: monument 0; stage 0 if its canon-chapter context else 1;
# standard 2; micro 3.
#
# --- pacing: the curve law (amended instrument spec SS3) --------------------
# Expected dwell of a presented beat = base(kind) + curve(its own gap),
# where gap is the record's attested interval before the beat (seconds,
# carried on the ledger record itself, read as data) and
#   curve(gap) = max_gap * gap / (gap + k)   (saturating-rational:
#   monotone in the gap, bounded by max_gap).
# A hidden span contributes curve over its AGGREGATED attested gap, curved
# once — never a sum of per-beat base dwells. There is no reading-time
# term: narration's pace is priced in the bases, not modelled here. The
# span before the first presented beat is cut entire (the Editors' edit):
# its expected price is 0.
# Every parameter (the per-kind bases, max_gap, k) comes from
# graph/data/curve-params.json, read at run time by the instrument and
# passed to the Model; nothing in this section hard-codes a price. The one
# exception, named: OUT_OF_TABLE_BASE_MS is the fallback for a beat kind
# absent from the artefact's bases table (the page's own baseDwell falls
# back the same way); every kind in the derived ledger is in the table, so
# the fallback is never exercised by this record.
OUT_OF_TABLE_BASE_MS = 900
#
# --- pacing: the printed dwell and the narration floor (edit SS3) ---------
# The derivation applies the whole price law — base + curve(gap) + the
# flight term — and the narration floor with it (a presented beat that
# shows a story prices at least narration_floor_s, 2.2 s; beats showing
# no story are printed unfloored), and prints each beat's dwell in the
# artefact as dwell_s. The model's expectation READS the printed dwell
# (joined by beat identity from the emitted ledger, the same join the
# flights take): no new model term is added for the floor, and where
# the printed dwell stands, the flight term is already inside it and
# is not added a second time. A beat the artefact prints no dwell for
# prices by the curve law above, as before.
#
# --- pacing: the printed dwell per stop (edit SS6, the cut registers) ----
# The re-priced artefact prints each beat's dwell at every depth stop
# (dwell_s_by_stop; dwell_s carries the reference cut's figure, stop 1).
# The join therefore reads per stop: a tenure function, which already
# carries its grain, takes the printed dwell for ITS stop, so the
# model's totals track each cut's own prices. A grain-less read (or a
# beat the artefact prints no per-stop dwell for) falls back to
# dwell_s, the reference cut — exact at stop 1, and the only figure a
# reader without a stop can honestly carry.
#
# --- pacing: the flight term (instrument spec SS3, as settled by the
# edit's owners, editors-session7-edit.md SS3) ------------------------------
# For a scope-change beat the expectation carries a third term: the beat's
# flight — the camera's flight-and-settle the beat causes — priced IN the
# beat, not forgiven by the settle allowance (the allowance is NOT widened
# for the class):
#   expected tenure = base(kind) + curve(own gap) + min(flight, cap)
#                     + span (curved once over its aggregated gap).
# The flight is read AS DATA from the artefact: per beat, the page record's
# flight value when the page carries one (seconds, mirroring gap), else
# the emitted ledger's per-beat flight joined by beat identity (sess,
# stage, label, kind). A beat with no flight value on either path carries
# no flight term in the point expectation — the model never invents a
# flight. But an unattested flight is an UNKNOWN, not a zero: for the
# tenure verdict the expectation carries it as a range, flight in
# [0, cap], and a measured tenure fails on the high side only beyond
# base + curve + span + cap + the settle allowance (the gate's ruling on
# the 2008a17 re-run: a default silently standing in for an unknown is a
# model defect of the same species as a self-resolving verification).
# The point expectation (predicted_beat_ms, and the tour totals summed
# from it) still prices an unattested flight at 0, because the artefact's
# printed durations — the totals' comparison term — price no flights.
# The cap is one
# maximum for motion across the edit (3.5 s, the span's maximum): when the
# artefact prints its own flight cap (curve-params or the emitted curve
# block), the printed value governs; until it does, the settlement's
# stated cap below governs and the model says which source priced it. A
# beat whose artefact flight exceeds the cap is a FLIGHT DEFECT (the
# renderer's to shorten, not a price to raise); a measured tenure whose
# implied flight exceeds the cap beyond the settle allowance is a flight
# defect on the TIMED denomination.
FLIGHT_CAP_SETTLEMENT_MS = 3500


def stamp_for(node):
    """(tIntro, tAmended) for a NODES record, by the authoring rules."""
    t, nid, fam = node.get("type"), node.get("id"), node.get("fam")
    ti, ta = 0, None
    if t == "verse":
        ti = 0
    elif t == "relation":
        ti, ta = 0, 5
    elif t == "sect":
        ti = 1
    elif t == "crux":
        ti, ta = 1, 1
    elif t == "office":
        ti, ta = 1, 4
    elif t == "position":
        ti = 2 if fam == "s2" else 1
    elif nid == "Lsub":
        ti, ta = 3, 4
    elif t in ("s6", "s6plan"):
        ti = 6
    else:
        ti = 2
    return ti, ta


def depth_class(node_type):
    if node_type == "anchor":
        return 0
    if node_type == "position":
        return 2
    if node_type == "relation":
        return 2
    return 1


def grain_of(beat):
    k = beat["kind"]
    if k == "monument":
        return 0
    if k == "stage":
        return 0 if beat.get("ctxLabel") == "The Canon" else 1
    if k == "standard":
        return 2
    return 3


class Model:
    def __init__(self, data, params=None):
        # Curve-law parameters, read at run time from the artefact that
        # prints them (graph/data/curve-params.json) by the instrument.
        # Pricing methods raise if they are absent: the model never
        # substitutes prices of its own.
        self.params = params
        if params:
            self.bases_ms = {k: v * 1000 for k, v in params["bases_s"].items()}
            self.max_gap_ms = params["max_gap_s"] * 1000
            self.curve_k_s = params["curve"]["k_s"]
        # The flight cap: the artefact's printed value governs when it
        # prints one (curve-params at run time, or the emitted ledger's
        # curve block, which the instrument hands over as data); until
        # then the settlement's stated cap governs, and the source is
        # named so a run can say which priced it.
        self.flight_cap_ms, self.flight_cap_source = self._flight_cap(data)
        # Per-beat flights carried on the emitted artefact itself, joined
        # by beat identity — the fallback path for when the page's own
        # records do not pass the flight through. Values in seconds.
        self.artefact_flights = data.get("artefactFlights") or {}
        # Per-beat printed dwells from the emitted artefact (dwell_s,
        # seconds), joined by beat identity — the expectation reads
        # them (see the printed-dwell section in the header). The
        # per-stop printings (dwell_s_by_stop, a list by depth stop)
        # ride alongside: the tenure functions read their own stop's
        # figure from this join (edit SS6).
        self.artefact_dwells = data.get("artefactDwells") or {}
        self.artefact_dwells_by_stop = data.get("artefactDwellsByStop") or {}
        # Per-beat introduced-node lists carried on the emitted artefact
        # itself, joined by beat identity ("node:" prefixes stripped by
        # the instrument): check 2's subject is identified from this
        # record, per the amended specification.
        self.artefact_intro = data.get("artefactIntro") or {}
        # Anchor id by the anchor's own label, for check 2's fallback:
        # the anchor of a beat's ctxLabel is the anchor the ctxLabel names.
        self.anchor_by_label = {a.get("label"): a["id"]
                                for a in data["anchors"] if a.get("label")}
        # The artefact's printed per-depth durations, for the MODEL-vs-
        # ARTEFACT comparison a run prints; None when unread.
        self.artefact_durations = data.get("artefactDurations")
        self.nodes = {n["id"]: n for n in data["nodes"]}          # NODES records
        self.anchors = {a["id"]: a for a in data["anchors"]}      # FAMILY + A_CONV
        self.anchor_intro = data["anchorIntro"]                   # ANCHOR_INTRO table
        self.ledger = data["ledger"]                              # beat records
        self.edges = data["edges"]
        # type lookup across ALL (anchors + nodes)
        self.types = {}
        for a in data["anchors"]:
            self.types[a["id"]] = "anchor"
        for n in data["nodes"]:
            self.types[n["id"]] = n.get("type")
        # stamps: computed here; page stamps kept only for a consistency note
        self.stamps = {}
        for n in data["nodes"]:
            ti, ta = stamp_for(n)
            istage = ISTAGE.get(n["id"])
            if n.get("type") == "position":
                istage = 1
            self.stamps[n["id"]] = {"tIntro": ti, "tAmended": ta, "iStage": istage}
        for a in data["anchors"]:
            ta = {"A-GC": 5, "A-CRUX": 1}.get(a["id"])
            self.stamps[a["id"]] = {"tIntro": self.anchor_intro.get(a["id"], 0),
                                    "tAmended": ta, "iStage": None}
        self.page_stamps = data.get("pageStamps") or {}
        # full-ledger introduction index per node id (first beat whose
        # intro list contains it); None = the ledger never introduces it
        self.full_intro = {}
        for j, b in enumerate(self.ledger):
            for nid in (b.get("intro") or []):
                if nid not in self.full_intro:
                    self.full_intro[nid] = j
        # children map (anchor id -> child node ids), from FAMILY data;
        # Session 6's nodes hang in the Lesser Canon's family (authoring rule)
        self.children = {a["id"]: list(a.get("children") or []) for a in data["anchors"]}
        lc = self.children.get("A-LC")
        if lc is not None:
            for nid in ("S6", "S6x", "S6plan"):
                if nid not in lc:
                    lc.append(nid)
        # parent anchor per node (via children lists)
        self.parent = {}
        for aid, kids in self.children.items():
            for k in kids:
                self.parent[k] = aid

    # -- the flight cap (data read, not a price of the model's own) -----------
    def _flight_cap(self, data):
        """(cap_ms, source): the first printed flight cap found, in order —
        curve-params (run time), its curve block, the emitted ledger's
        curve block — else the settlement's stated cap, named as such."""
        cands = []
        p = self.params or {}
        cands.append(("curve-params.json", p))
        cands.append(("curve-params.json curve block", p.get("curve") or {}))
        cands.append(("the emitted ledger's curve block",
                      data.get("artefactCurve") or {}))
        for source, d in cands:
            for key in ("flight_cap_s", "max_flight_s", "flight_max_s"):
                if d.get(key) is not None:
                    return d[key] * 1000, f"printed in {source} as {key}"
        return (FLIGHT_CAP_SETTLEMENT_MS,
                "the settlement's stated cap (edit SS3) — the artefact "
                "prints no flight cap yet")

    # -- stamp consistency (data note, not a check) ---------------------------
    def stamp_disagreements(self):
        out = []
        for nid, ps in self.page_stamps.items():
            ms = self.stamps.get(nid)
            if not ms:
                continue
            if ps.get("tIntro") != ms["tIntro"] or (ps.get("tAmended") or None) != ms["tAmended"]:
                out.append({"id": nid, "page": ps, "model": ms})
        return out

    # -- beats ----------------------------------------------------------------
    def beat_identity(self, beat):
        return {"session": beat["sess"], "stage": beat["stage"],
                "label": beat["label"], "kind": beat["kind"],
                "ctx": beat.get("ctxLabel")}

    def presented(self, grain):
        """Beats presented at a depth stop, by the model's grain rule."""
        return [b for b in self.ledger if grain_of(b) <= grain]

    def presented_counts(self):
        return {g: len(self.presented(g)) for g in range(4)}

    # -- pacing (the curve law; parameters from the artefact) ------------------
    def _require_params(self):
        if not self.params:
            raise RuntimeError(
                "curve-law parameters absent: the model prices nothing "
                "from its own table — graph/data/curve-params.json must "
                "be read at run time and passed to the Model")

    def curve_ms(self, gap_s):
        """curve(gap) in ms: max_gap * gap / (gap + k), saturating-rational;
        an unattested gap (0) prices as no time."""
        self._require_params()
        if not gap_s or gap_s <= 0:
            return 0.0
        return self.max_gap_ms * gap_s / (gap_s + self.curve_k_s)

    def base_dwell_ms(self, beat):
        self._require_params()
        return self.bases_ms.get(beat["kind"], OUT_OF_TABLE_BASE_MS)

    def printed_dwell_ms(self, beat, grain=None):
        """The beat's dwell as printed in the emitted artefact (ms),
        joined by beat identity, or None when the artefact prints
        no dwell for it. With a grain, the figure is the artefact's
        per-stop printing for that stop (dwell_s_by_stop[grain], edit
        SS6); without one — or where no per-stop printing stands —
        it is dwell_s, the reference cut's figure. The printed figure
        already carries the whole price law — base + curve(gap) + the
        flight term — and the narration floor where the beat shows
        a story, at the stop it prices."""
        ident = (beat.get("sess"), beat.get("stage"), beat.get("label"),
                 beat.get("kind"))
        if grain is not None:
            by_stop = self.artefact_dwells_by_stop.get(ident)
            if by_stop is not None and grain < len(by_stop) \
                    and by_stop[grain] is not None:
                return by_stop[grain] * 1000
        v = self.artefact_dwells.get(ident)
        return v * 1000 if v is not None else None

    def dwell_ms(self, beat, grain=None):
        """Expected dwell of a beat: the artefact's printed dwell when
        it prints one (at the caller's stop, when one is carried; the
        floor included — no new model term); else base(kind) +
        curve(its own gap). No reading-time term."""
        printed = self.printed_dwell_ms(beat, grain)
        if printed is not None:
            return printed
        return self.base_dwell_ms(beat) + self.curve_ms(beat.get("gap") or 0)

    # -- pacing: the flight term ----------------------------------------------
    def flight_ms(self, beat):
        """The beat's flight (ms) read as data, or None when the artefact
        carries no flight for it on either path. Page path first: the page
        record's flight (seconds, mirroring its gap) or flight_s; an
        explicit flight_ms key reads as ms. Artefact path: the emitted
        ledger's per-beat flight joined by beat identity."""
        for key, scale in (("flight", 1000), ("flight_s", 1000),
                           ("flight_ms", 1)):
            v = beat.get(key)
            if v is not None:
                return v * scale
        ident = (beat.get("sess"), beat.get("stage"), beat.get("label"),
                 beat.get("kind"))
        v = self.artefact_flights.get(ident)
        return v * 1000 if v is not None else None

    def has_flight_terms(self):
        """True when the artefact carries a flight for at least one beat —
        the reading that says the flight half of the settlement has
        landed in the data this model prices from."""
        return any(self.flight_ms(b) is not None for b in self.ledger)

    def flight_term_ms(self, beat):
        """The flight's contribution to the beat's expected tenure:
        min(flight, cap); 0 when the artefact carries no flight for it."""
        f = self.flight_ms(beat)
        return min(f, self.flight_cap_ms) if f is not None else 0.0

    def flight_over_cap(self, beat):
        """True when the beat's artefact flight exceeds the cap — a
        flight defect on the data reading, naming the beat."""
        f = self.flight_ms(beat)
        return f is not None and f > self.flight_cap_ms

    def flight_defects(self, grain):
        """Flight defects among the beats presented at a grain: artefact
        flights beyond the cap, each naming its beat."""
        out = []
        for b in self.presented(grain):
            if self.flight_over_cap(b):
                out.append({"identity": self.beat_identity(b),
                            "flightMs": round(self.flight_ms(b)),
                            "capMs": round(self.flight_cap_ms)})
        return out

    def span_before_first(self, grain):
        """The span before the first presented beat is cut entire (the
        Editors' edit): its expected price is 0 at every grain."""
        return 0

    def span_after(self, grain, presented_pos):
        """Model span (ms) after the presented beat at presented_pos:
        the curve over the AGGREGATED attested gap of the full-ledger
        beats strictly between it and the next presented beat, curved
        once — never a sum of per-beat dwells."""
        pres = self.presented(grain)
        if presented_pos >= len(pres):
            return 0
        a = self.ledger.index(pres[presented_pos])
        b = (self.ledger.index(pres[presented_pos + 1])
             if presented_pos + 1 < len(pres) else len(self.ledger))
        return self.curve_ms(sum(x.get("gap") or 0 for x in self.ledger[a + 1:b]))

    def hidden_between(self, grain, presented_pos):
        """Identities of the hidden beats inside the span after a
        presented beat, with each one's model boundary offset and the
        nodes it introduces. Offsets are ms from the PRESENTED beat's
        application (its tenure's start), under the span's share law: a
        hidden beat's moment is the presented beat's dwell plus the
        span's price times its share — the attested gap accumulated
        before it over the span's whole attested gap, in ledger order;
        a span whose gaps are all unattested prices 0 and its beats land
        together at the dwell's end."""
        pres = self.presented(grain)
        a = self.ledger.index(pres[presented_pos])
        b = (self.ledger.index(pres[presented_pos + 1])
             if presented_pos + 1 < len(pres) else len(self.ledger))
        dwell = self.dwell_ms(pres[presented_pos], grain)
        span = self.span_after(grain, presented_pos)
        total_gap = sum(x.get("gap") or 0 for x in self.ledger[a + 1:b])
        out, cum = [], 0.0
        for j in range(a + 1, b):
            hb = self.ledger[j]
            off = dwell + (span * cum / total_gap if total_gap > 0 else 0)
            out.append({"ledgerPos": j, "identity": self.beat_identity(hb),
                        "boundaryOffsetMs": round(off),
                        "intro": list(hb.get("intro") or [])})
            cum += hb.get("gap") or 0
        return out

    def predicted_beat_ms(self, grain, presented_pos):
        """Model milliseconds a presented beat occupies after it applies:
        its expected dwell (base + curve of its own gap), plus its flight
        term (min(flight, cap), for the scope-change beats that carry
        one), plus its span (the curve over the span's aggregated
        attested gap). Settle time excluded; measured separately. The
        flight prices the tenure's total; the span's internal boundary
        offsets (hidden_between) stay stated under the dwell+span law,
        the flight's place inside the tenure being the renderer's
        animation, not the model's law."""
        pres = self.presented(grain)
        beat = pres[presented_pos]
        if self.printed_dwell_ms(beat, grain) is not None:
            # the printed dwell already carries the flight term; adding
            # it again would price the flight twice
            return (self.dwell_ms(beat, grain)
                    + self.span_after(grain, presented_pos))
        return (self.dwell_ms(beat, grain) + self.flight_term_ms(beat)
                + self.span_after(grain, presented_pos))

    def predicted_beat_range_ms(self, grain, presented_pos):
        """The tenure verdict's expectation for a presented beat, as a
        range (lo_ms, hi_ms, flight_ms_or_None). When the beat's flight
        is attested, the range is the point expectation itself (lo == hi
        == predicted_beat_ms) and the attested law prices the tenure.
        When the flight is unattested — null or absent on both the page
        path and the artefact path — the flight is carried as unknown
        within the cap: lo prices it at 0, hi at the cap, and the
        verdict (the instrument's check 3) fails a measured tenure on
        the high side only beyond hi + the settle allowance, and on the
        low side only below half of lo, the minimum expectation."""
        pres = self.presented(grain)
        beat = pres[presented_pos]
        f = self.flight_ms(beat)
        if f is not None:
            p = self.predicted_beat_ms(grain, presented_pos)
            return p, p, f
        lo = (self.dwell_ms(beat, grain)
              + self.span_after(grain, presented_pos))
        return lo, lo + self.flight_cap_ms, None

    def predicted_tour_ms(self, grain):
        pres = self.presented(grain)
        return (self.span_before_first(grain)
                + sum(self.predicted_beat_ms(grain, i) for i in range(len(pres))))

    # -- state sets -------------------------------------------------------------
    def office_ejected(self, station):
        """Record law: Session 4's arbitration ejects the Office from the
        anchor set; on the canon axis the ejection holds from Session 4's
        stop (station 4) onward."""
        return station >= 4

    def anchor_state_set(self, station):
        out = set()
        for aid in self.anchors:
            if self.anchor_intro.get(aid, 0) > station:
                continue
            if aid == "A-OFF" and self.office_ejected(station):
                continue
            out.add(aid)
        return out

    def ambient_state_set(self, station, stop):
        """Rest state, depth configured at `stop`, nothing expanded:
        anchors of the station + every record introduced by the station
        whose depth class the stop admits."""
        out = set(self.anchor_state_set(station))
        for nid, st in self.stamps.items():
            if nid in self.anchors:
                continue
            if st["tIntro"] <= station and depth_class(self.types.get(nid)) <= stop:
                out.add(nid)
        return out

    def tour_state_set(self, ledger_pos):
        """Nodes the ledger has introduced at or before a full-ledger
        position (introduction law only; depth/roles applied by caller)."""
        return {nid for nid, j in self.full_intro.items() if j <= ledger_pos}

    def depth_admitted(self, nid, stop):
        return depth_class(self.types.get(nid)) <= stop
