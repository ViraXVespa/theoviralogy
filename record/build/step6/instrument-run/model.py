"""Independent model for the Session 7 screening instrument.

Computes expected state sets, presented-beat lists, and pacing arithmetic
from the page's DATA VALUES ONLY (node/edge/ledger records read out of the
page as values). None of the page's visibility, depth, grain, or dwell
functions is called or consulted: the stamp rules, depth-class rule, grain
rule, and dwell table below are re-implemented here from the record's own
definitions (plan SS1-SS3; the page source was read by the specifiers and
the rules are restated in this file's comments so the model can be audited
against the record without running the page's code).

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
# Base dwell per kind (ms): the record's pricing table at defe24f.
BASE_DWELL = {"micro": 480, "standard": 850, "stage": 1500, "monument": 4200}
BASE_DWELL_DEFAULT = 900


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


def base_dwell(beat):
    return BASE_DWELL.get(beat["kind"], BASE_DWELL_DEFAULT)


def dwell_for(beat):
    base = base_dwell(beat)
    w = beat.get("words") or 0
    if not beat.get("hasX"):
        return base
    read = 450 + w * 205
    return max(base, min(read, 6200))


class Model:
    def __init__(self, data):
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

    def span_before_first(self, grain):
        pres = self.presented(grain)
        if not pres:
            return 0
        first = self.ledger.index(pres[0])
        return sum(base_dwell(b) for b in self.ledger[:first])

    def span_after(self, grain, presented_pos):
        """Model span (ms) after the presented beat at presented_pos:
        summed base dwells of the full-ledger beats strictly between it
        and the next presented beat."""
        pres = self.presented(grain)
        if presented_pos >= len(pres):
            return 0
        a = self.ledger.index(pres[presented_pos])
        b = (self.ledger.index(pres[presented_pos + 1])
             if presented_pos + 1 < len(pres) else len(self.ledger))
        return sum(base_dwell(x) for x in self.ledger[a + 1:b])

    def hidden_between(self, grain, presented_pos):
        """Identities of the hidden beats inside the span after a
        presented beat, with each one's model boundary offset (ms from
        the span's start) and the nodes it introduces."""
        pres = self.presented(grain)
        a = self.ledger.index(pres[presented_pos])
        b = (self.ledger.index(pres[presented_pos + 1])
             if presented_pos + 1 < len(pres) else len(self.ledger))
        out, off = [], 0
        for j in range(a + 1, b):
            hb = self.ledger[j]
            out.append({"ledgerPos": j, "identity": self.beat_identity(hb),
                        "boundaryOffsetMs": off,
                        "intro": list(hb.get("intro") or [])})
            off += base_dwell(hb)
        return out

    def predicted_beat_ms(self, grain, presented_pos):
        """Model milliseconds a presented beat occupies after it applies:
        dwellFor + spanAfter (settle time excluded; measured separately)."""
        pres = self.presented(grain)
        return dwell_for(pres[presented_pos]) + self.span_after(grain, presented_pos)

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
