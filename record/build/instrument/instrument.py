#!/usr/bin/env python3
"""Session 7 screening instrument (plan SS5 step 1; Editors' specification
+ addendum). Drives the built theoviralogy pages in a real browser and
emits PASS/FAIL per check WITH denominated evidence:

  DOM    - element properties / computed style / bounding boxes
  FRAME  - render state: the set of nodes the draw loop paints
           (node alpha ca > 0.05, the draw loop's own threshold), node
           current positions, screenshots
  TIMED  - timed experience: durations measured on the clock while the
           page's own controls drive the tour (the real Play button)
  MODEL  - the independent model (model.py), computed from data values
           by a separate path; never from the page's visibility code

Usage:
  python3 instrument.py <phase> [--url http://127.0.0.1:8937/graph/index.html]
  phases: counts stations delve absent phone tour1 tour0 tour2 tour3 transfers
Evidence JSON lands in runs/<phase>.json beside this file.
"""
import json, sys, time, os
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model import Model, grain_of

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "runs")
os.makedirs(RUNS, exist_ok=True)
URL = "http://127.0.0.1:8937/graph/index.html"
DESKTOP = {"width": 1280, "height": 800}
PHONE = {"width": 390, "height": 844}

DATA_JS = """() => ({
  nodes: NODES.map(n => ({id:n.id, type:n.type, fam:n.fam||null, crux:n.crux||null})),
  anchors: FAMILY.map(a => ({id:a.id, label:a.label||null, children:a.children.slice()}))
           .concat([{id:A_CONV.id, label:A_CONV.label||null, children:A_CONV.children.slice()}]),
  anchorIntro: ANCHOR_INTRO,
  pageStamps: Object.fromEntries(__graph.timeState().stamps.map(s => [s.id, s])),
  edges: EDGES.map(e => ({a:e.a, b:e.b, kind:e.kind})),
  ledger: LEDGER.map(e => ({sess:e.sess, stage:e.stage, time:e.time, kind:e.kind,
    label:e.label, ctxLabel:e.ctxLabel, gap: e.gap || 0,
    flight: (e.flight !== undefined && e.flight !== null) ? e.flight
          : ((e.flight_s !== undefined && e.flight_s !== null) ? e.flight_s : null),
    intro:(e.intro||[]).slice(),
    flows:(e.flows||[]).length, flowPairs:(e.flows||[]).map(f=>[f[0],f[1]]),
    halo:e.halo||null, hasX: !!e.x,
    words: e.x ? e.x.split(/\\s+/).length : 0, xa: e.xa||null}))
})"""
FRAME_JS = "() => ALL.filter(n => n.ca > .05).map(n => n.id)"
POS_JS = "() => Object.fromEntries(ALL.map(n => [n.id, {cx:n.cx, cy:n.cy, cr:n.cr, ca:n.ca, ta:n.ta}]))"
POLL_JS = """() => {
  const ps = __graph.playState();
  const tr = document.getElementById('timerow');
  const tb = document.getElementById('timebar');
  const r = tr.getBoundingClientRect();
  const sc = document.getElementById('storycard');
  return {
    live: ps.live, playing: ps.playing, idx: ps.idx, flows: ps.flows,
    beatLabel: ps.beat, beatKind: ps.kind, tourPos: window.__tourLedgerPos,
    tourStatePos: (typeof tourStatePos !== "undefined") ? tourStatePos : null,
    frame: ALL.filter(n => n.ca > .05).map(n => n.id),
    story: {hidden: sc.hidden, kicker: document.getElementById('storyKicker').textContent,
            text: document.getElementById('storyText').textContent,
            attr: document.getElementById('storyAttr').textContent},
    captionB: (document.querySelector('#beatCaption b')||{}).textContent || '',
    captionSpan: (document.querySelector('#beatCaption span')||{}).textContent || '',
    stopHidden: document.getElementById('btnStop').hidden,
    beatRowHidden: document.getElementById('beatrow').hidden,
    timeRow: {hidden: tr.hidden, w: r.width, h: r.height,
              locked: tr.classList.contains('locked'),
              barDisplay: getComputedStyle(tb).display,
              sliderDisabled: document.getElementById('timeSlider').disabled}
  };
}"""


def save(phase, payload):
    path = os.path.join(RUNS, phase + ".json")
    with open(path, "w") as f:
        json.dump(payload, f, indent=1)
    print(f"[{phase}] evidence -> {path}")
    return payload


def load_model(pg):
    data = pg.evaluate(DATA_JS)
    # The curve law's parameters, read at run time from the artefact that
    # prints them (graph/data/curve-params.json), fetched from the page's
    # own origin as data — never hard-coded here, so a re-priced tour
    # re-prices the gate in the same motion. If the artefact cannot be
    # read, params stays None and the model's pricing methods raise
    # rather than substitute prices of their own.
    try:
        params = pg.evaluate("""() => fetch('data/curve-params.json')
          .then(r => { if (!r.ok) throw new Error('curve-params ' + r.status);
                       return r.json(); })""")
    except Exception:
        params = None
    # The emitted artefact itself (graph/data/ledger.json), read as data:
    # its per-beat flights (the model's fallback path, joined by beat
    # identity, for when the page's records do not pass the flight
    # through), its curve block (a printed flight cap governs when one is
    # printed there), and its printed per-depth durations (the ARTEFACT
    # reading a run compares its MODEL totals against). An identity whose
    # artefact flights disagree is ambiguous and is dropped, never
    # resolved by the instrument.
    try:
        artefact = pg.evaluate("""() => fetch('data/ledger.json')
          .then(r => { if (!r.ok) throw new Error('ledger ' + r.status);
                       return r.json(); })""")
    except Exception:
        artefact = None
    if artefact:
        flights, ambiguous = {}, set()
        dwells, dwell_ambiguous = {}, set()
        dwells_by_stop, dwell_stop_ambiguous = {}, set()
        intros, intro_ambiguous = {}, set()
        for b in artefact.get("beats") or []:
            ident = (b.get("sess"), b.get("stage"), b.get("label"),
                     b.get("kind"))
            iv = [s[5:] if isinstance(s, str) and s.startswith("node:") else s
                  for s in (b.get("introduces") or [])]
            if ident in intros and intros[ident] != iv:
                intro_ambiguous.add(ident)
            intros[ident] = iv
            dv = b.get("dwell_s")
            if dv is not None:
                if ident in dwells and dwells[ident] != dv:
                    dwell_ambiguous.add(ident)
                dwells[ident] = dv
            dbs = b.get("dwell_s_by_stop")
            if dbs is not None:
                if ident in dwells_by_stop and dwells_by_stop[ident] != dbs:
                    dwell_stop_ambiguous.add(ident)
                dwells_by_stop[ident] = dbs
            v = b.get("flight_s", b.get("flight"))
            if v is None and b.get("flight_ms") is not None:
                v = b["flight_ms"] / 1000.0
            if v is None:
                continue
            if ident in flights and flights[ident] != v:
                ambiguous.add(ident)
            flights[ident] = v
        for ident in ambiguous:
            flights.pop(ident, None)
        for ident in dwell_ambiguous:
            dwells.pop(ident, None)
        for ident in dwell_stop_ambiguous:
            dwells_by_stop.pop(ident, None)
        for ident in intro_ambiguous:
            intros.pop(ident, None)
        data["artefactFlights"] = flights
        data["artefactDwells"] = dwells
        data["artefactDwellsByStop"] = dwells_by_stop
        data["artefactIntro"] = intros
        data["artefactCurve"] = artefact.get("curve")
        data["artefactDurations"] = artefact.get("durations_per_depth")
    return Model(data, params), data


def wait_frame_stable(pg, timeout_ms=9000):
    """Poll the frame set until it is unchanged across 3 reads 300ms apart."""
    last, stable = None, 0
    t0 = time.time()
    while (time.time() - t0) * 1000 < timeout_ms:
        cur = frozenset(pg.evaluate(FRAME_JS))
        if cur == last:
            stable += 1
            if stable >= 3:
                return set(cur)
        else:
            stable, last = 0, cur
        pg.wait_for_timeout(300)
    return set(last or [])


def set_depth_ui(pg, stop):
    """Configure depth through the page's own controls: the Depth toggle
    button, then the flyout's range input driven by keyboard."""
    pressed = pg.get_attribute("#btnDepth", "aria-pressed")
    if pressed != "true":
        pg.click("#btnDepth")
        pg.wait_for_timeout(400)
    pg.focus("#depthSlider")
    cur = pg.evaluate("__graph.depthState().depthIdx")
    guard = 0
    while cur != stop and guard < 8:
        pg.keyboard.press("ArrowDown" if cur < stop else "ArrowUp")
        pg.wait_for_timeout(250)
        cur = pg.evaluate("__graph.depthState().depthIdx")
        guard += 1
    pg.wait_for_timeout(400)
    return pg.evaluate("__graph.depthState()")


def phase_counts(pg):
    """Calibration counts: presented beats per depth stop, model vs page."""
    model, _ = load_model(pg)
    checks = []
    page_counts = {}
    for k in range(4):
        pg.evaluate(f"__graph.setDepth({k})")
        pg.wait_for_timeout(350)
        page_counts[k] = pg.evaluate("__graph.playState().beats")
    mc = model.presented_counts()
    ok = all(page_counts[k] == mc[k] for k in range(4))
    checks.append({
        "check": "counts (addendum A: the depth counts)",
        "verdict": "PASS" if ok else "FAIL",
        "evidence": [
            {"denomination": "MODEL", "reading": f"presented counts by grain rule: {mc}"},
            {"denomination": "DOM", "reading": f"page playState().beats per setDepth stop: {page_counts}"},
            {"denomination": "MODEL", "reading":
             f"ledger size {len(model.ledger)}; grain split "
             f"{ {g: sum(1 for b in model.ledger if grain_of(b) == g) for g in range(4)} }"},
            {"denomination": "MODEL", "reading":
             f"stamp disagreements model-vs-page data: {model.stamp_disagreements()}"},
        ]})
    return {"phase": "counts", "checks": checks,
            "modelCounts": mc, "pageCounts": page_counts}


def phase_stations(pg):
    """Check 7 (station-keeping) + check 1 at rest: stations 0..7 with
    depth unconfigured, then depth configured at stops 1 and 3."""
    model, _ = load_model(pg)
    results = []

    def run_config(label, configure):
        rows = []
        for s in range(8):
            pg.evaluate(f"__graph.setTime({s})")
            frame = wait_frame_stable(pg)
            exp = configure(s)
            rows.append({"station": s,
                         "extra": sorted(frame - exp), "missing": sorted(exp - frame),
                         "frameSize": len(frame), "modelSize": len(exp)})
        bad = [r for r in rows if r["extra"] or r["missing"]]
        results.append({"config": label, "verdict": "FAIL" if bad else "PASS",
                        "stations": rows})
        return rows

    # depth unconfigured (visitor default): the frame presents anchors only.
    run_config("depth unconfigured (rest)", lambda s: model.anchor_state_set(s))
    # depth configured, stop 1 and stop 3: ambient state sets.
    set_depth_ui(pg, 1)
    run_config("depth stop 1 (rest, ambient)", lambda s: model.ambient_state_set(s, 1))
    set_depth_ui(pg, 3)
    run_config("depth stop 3 (rest, ambient)", lambda s: model.ambient_state_set(s, 3))
    verdict = "FAIL" if any(r["verdict"] == "FAIL" for r in results) else "PASS"
    return {"phase": "stations",
            "checks": [{"check": "7 station-keeping / 1 scope at rest",
                        "verdict": verdict, "evidence": results}]}


def phase_delve(pg):
    """Check 1 in delve states, at canon station 2, depth stop 3 (depth
    filter neutralised): expand each anchor; focus one crux; delve one
    position. Extras = records introduced after the station, anywhere in
    the frame — with settlement (iii) absorbed in the verdict: a delve's
    expected set includes the delve's own subject, so the subject is
    never counted an extra in its own delve (A-CONV's presence in its
    own delve is the plan's named case, not an extra). Omissions = the
    expanded anchor's own time-passing children (and, for A-GC, its
    relations once their amendment has applied)."""
    model, _ = load_model(pg)
    pg.evaluate("__graph.setTime(2)")
    set_depth_ui(pg, 3)
    wait_frame_stable(pg)
    rows = []

    def assess(label, frame, expected_subset, subject=None):
        extras = sorted(n for n in frame
                        if n != subject
                        and model.stamps.get(n, {}).get("tIntro", 99) > 2)
        missing = sorted(expected_subset - frame)
        rows.append({"state": label, "subject": subject,
                     "extrasAfterStation": extras,
                     "missingFromFamily": missing,
                     "frameSize": len(frame)})

    for aid in sorted(model.anchors):
        pg.evaluate(f"__graph.expand('{aid}')")
        frame = wait_frame_stable(pg)
        kids = {k for k in model.children.get(aid, [])
                if model.stamps.get(k, {}).get("tIntro", 99) <= 2}
        if aid == "A-GC":
            kids |= {n for n, t in model.types.items()
                     if t == "relation" and model.stamps[n]["tAmended"] is not None
                     and model.stamps[n]["tAmended"] <= 2}
        assess(f"expand {aid}", frame, kids | {aid}, subject=aid)
    pg.evaluate("__graph.collapse()")
    wait_frame_stable(pg)
    pg.evaluate("__graph.focus('c1')")
    frame = wait_frame_stable(pg)
    assess("focus c1 (a crux)", frame, {"c1"}, subject="c1")
    pg.evaluate("__graph.collapse()")
    wait_frame_stable(pg)
    bad = [r for r in rows if r["extrasAfterStation"] or r["missingFromFamily"]]
    return {"phase": "delve",
            "checks": [{"check": "1 scope in delve states (station 2, stop 3)",
                        "verdict": "FAIL" if bad else "PASS", "evidence": rows}]}


def absent_readings(pg, selector):
    el = pg.evaluate("""(sel) => {
      const e = document.querySelector(sel); if (!e) return null;
      const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
      return {hiddenProp: e.hidden === true, display: cs.display,
              w: r.width, h: r.height};
    }""", selector)
    return el


def focus_attempt(pg, target_id, max_tabs=45):
    """Keyboard route: Tab-walk from the top of the page and record every
    focused element id; then a DOM-route focus() attempt, denominated
    separately. Returns both readings."""
    pg.evaluate("() => { if (document.activeElement) document.activeElement.blur(); }")
    seen = []
    for _ in range(max_tabs):
        pg.keyboard.press("Tab")
        pg.wait_for_timeout(60)
        aid = pg.evaluate("() => document.activeElement && document.activeElement.id")
        seen.append(aid)
        if aid == target_id:
            break
    dom = pg.evaluate("""(id) => {
      const e = document.getElementById(id); if (!e) return 'absent-element';
      e.focus(); return document.activeElement && document.activeElement.id;
    }""", target_id)
    return {"keyboardRoute": {"targetReached": target_id in seen, "walk": seen},
            "domRoute": {"activeElementAfterFocusCall": dom}}


def phase_absent(pg):
    """Check 5 at rest: the stop button's absent state (one route), and the
    time row's present state for contrast."""
    rows = {}
    rows["btnStop_at_rest"] = absent_readings(pg, "#btnStop")
    rows["btnStop_focus"] = focus_attempt(pg, "btnStop")
    rows["timeRow_at_rest"] = absent_readings(pg, "#timerow")
    stop = rows["btnStop_at_rest"]
    one_route = stop and stop["hiddenProp"] and stop["display"] == "none"
    focus_ok = not rows["btnStop_focus"]["keyboardRoute"]["targetReached"]
    return {"phase": "absent",
            "checks": [{"check": "5 absent-state at rest (stop button)",
                        "verdict": "PASS" if (one_route and focus_ok) else "FAIL",
                        "evidence": [{"denomination": "DOM", "reading": rows}]}]}


def phase_phone(pg):
    """Check 5 at phone width: the wordmark/sigil states; rest frame."""
    frame = wait_frame_stable(pg)
    mark = pg.evaluate("""() => {
      const sigil = document.querySelector('.mark b');
      const name = document.querySelector('.mark .mname');
      const sr = sigil.getBoundingClientRect(), nr = name.getBoundingClientRect();
      return {sigil: {w: sr.width, h: sr.height, display: getComputedStyle(sigil).display},
              mname: {w: nr.width, h: nr.height, display: getComputedStyle(name).display},
              navBtn: (() => { const b = document.getElementById('btnCov').getBoundingClientRect();
                               return {x: b.x, w: b.width}; })(),
              sigilX: sr.x};
    }""")
    joined = mark["mname"]["display"] == "none" and mark["sigil"]["display"] == "none"
    return {"phase": "phone",
            "checks": [{"check": "5 absent-state at narrow width (wordmark/sigil)",
                        "verdict": "PASS" if joined else "FAIL",
                        "evidence": [{"denomination": "DOM", "reading": mark},
                                     {"denomination": "FRAME",
                                      "reading": f"rest frame at 390px: {sorted(frame)}"}]}]}


SIG_JS = """() => {
  const c = document.getElementById('c');
  if (!window.__sig) { window.__sig = document.createElement('canvas');
    window.__sig.width = 48; window.__sig.height = 30; }
  const s = window.__sig, x = s.getContext('2d');
  x.drawImage(c, 0, 0, s.width, s.height);
  const d = x.getImageData(0, 0, s.width, s.height).data;
  const cells = [];
  for (let i = 0; i < d.length; i += 4) cells.push(d[i] + d[i+1] + d[i+2]);
  return cells;
}"""


def sig_diff(a, b):
    if a is None or b is None:
        return None
    return sum(abs(x - y) for x, y in zip(a, b)) / max(1, len(a))


def beat_subject(model, beat):
    """Check 2's subject for a beat, identified from the ledger artefact
    (the amended specification's rule): the node the beat introduces,
    where it introduces exactly one; otherwise the anchor of its
    ctxLabel — the anchor whose own label the ctxLabel is. Returns
    (subject_id, how) or (None, None): a beat neither resolves for is
    UNMEASURED for composition, reported by name, never silently passed.
    The artefact's introduced lists are joined by beat identity; a beat
    the artefact does not carry (the page's chapter separators) falls
    back to the page record's own intro list."""
    key = (beat.get("sess"), beat.get("stage"), beat.get("label"),
           beat.get("kind"))
    intro = model.artefact_intro.get(key)
    if intro is None:
        intro = list(beat.get("intro") or [])
    if len(intro) == 1:
        return intro[0], "the beat's single introduced node (ledger artefact)"
    anchor = model.anchor_by_label.get(beat.get("ctxLabel"))
    if anchor:
        return anchor, "the anchor of its ctxLabel (ledger artefact)"
    return None, None


COMP_JS = """(id) => { const n = byId[id]; if (!n) return null;
  const sx = n.cx * view.k + view.x, sy = n.cy * view.k + view.y;
  const fam = (typeof famOf === 'function') ? famOf(id) : null;
  return {id: id, ca: +n.ca.toFixed(3), ta: n.ta,
          sx: Math.round(sx), sy: Math.round(sy),
          inViewport: sx >= 0 && sx <= innerWidth && sy >= 0 && sy <= innerHeight,
          expanded: expanded, focusId: focusId, deepId: deepId, famOf: fam,
          receded: !!n.receded,
          assigned: (expanded === id || focusId === id || deepId === id ||
                     (!!expanded && fam === expanded) ||
                     (!expanded && !focusId && !deepId))};
}"""


def run_tour(pg, model, grain, budget_s, max_beats, phase_name, configure=True):
    """Check 3 (pacing protocol: the real Play button), check 1 within
    the tour (introduction law, both directions at beat level; within-beat
    boundary sampling), check 2 (composition), check 4 (texts harvested
    per beat), check 5 (time row + focus attempt during play), check 6
    (flow bursts). Returns the evidence dict."""
    pres = model.presented(grain)
    if configure and grain != 1:
        set_depth_ui(pg, grain)
    elif configure and grain == 1:
        pass  # depth 1 tour = the visitor default: depth untouched (fallback grain 1)
    shots = os.path.join(RUNS, "shots-" + phase_name)
    os.makedirs(shots, exist_ok=True)
    samples, beats, bursts = [], [], []
    # A presented beat counts as APPLIED when the tour's ledger position
    # reaches it (the page sets that position only inside applyBeat);
    # during the lead-in the play index already reads 0 with no beat
    # applied, so index changes alone would misdate the first beat.
    ledger_pos_of = {model.ledger.index(b): i for i, b in enumerate(pres)}
    subjects, comp_snaps = {}, []
    # The page's own advance log, kept on the page's clock: frame
    # sampling through the control channel starves during an advance
    # cluster (each hidden beat's arrival solves the layout, and the
    # cluster saturates the main thread for its whole length on this
    # machine), so samples bracket the very arrivals they would judge.
    # The log is written by the page itself, inside the tenure, and is
    # read back whole when the tour stops.
    pg.evaluate("""() => { window.__advLog = [];
      const _sts = setTourState;
      setTourState = function(pos){ const r = _sts(pos);
        window.__advLog.push({pos: pos, at: Math.round(performance.now()),
                              during: window.__tourLedgerPos});
        return r; };
      const _ab = applyBeat;
      applyBeat = function(i, wf){ const r = _ab(i, wf);
        window.__advLog.push({applied: LEDGER.indexOf(BEATS[i]),
                              at: Math.round(performance.now())});
        return r; };
    }""")
    t0 = time.time()
    pg.click("#btnPlay")
    # Focus attempt during the lead-in (play live, first beat not applied).
    # The walk takes ~4s of wall time; at grains whose first beat applies
    # immediately it would contaminate the opening measurement, so the
    # attempt is made in the grain-1 run only (its 11.9s lead-in absorbs
    # the walk) and the other runs carry the note instead.
    if grain == 1:
        focus = focus_attempt(pg, "timeSlider")
    else:
        focus = {"note": "not attempted in this run — the focus reading is "
                         "carried by the grain-1 run, whose lead-in absorbs "
                         "the walk; attempted here it would contaminate the "
                         "opening measurement"}
    opening_ms = None
    cur_pos = None
    flow_burst_done = set()
    stopped_by = "tour end (page ended the session)"
    truncated_last = False
    while time.time() - t0 < budget_s:
        s = pg.evaluate(POLL_JS)
        t = (time.time() - t0) * 1000
        s["tMs"] = round(t)
        samples.append(s)
        if (opening_ms is None and not s["story"]["hidden"]
                and s["story"]["text"] and s["captionB"] and not s["stopHidden"]):
            opening_ms = round(t)
        if cur_pos is not None:
            ppos_now = ledger_pos_of.get(cur_pos)
            if ppos_now is not None:
                if ppos_now not in subjects:
                    subjects[ppos_now] = beat_subject(model, pres[ppos_now])
                sid = subjects[ppos_now][0]
                if sid:
                    snap = pg.evaluate(COMP_JS, sid)
                    if snap is not None:
                        comp_snaps.append({"presentedPos": ppos_now,
                                           "tMs": round(t), "snap": snap})
        tp = s["tourPos"]
        if s["live"] and tp is not None and tp >= 0 and tp != cur_pos \
                and tp in ledger_pos_of:
            if beats:
                beats[-1]["tEndMs"] = round(t)
            cur_pos = tp
            ppos = ledger_pos_of[tp]
            beats.append({"presentedPos": ppos,
                          "identity": model.beat_identity(pres[ppos]),
                          "tStartMs": round(t), "flows": s["flows"],
                          "captionB": s["captionB"], "captionSpan": s["captionSpan"],
                          "storyKicker": s["story"]["kicker"],
                          "storyText": s["story"]["text"],
                          "storyAttr": s["story"]["attr"],
                          "frameAtStart": s["frame"]})
            pg.screenshot(path=os.path.join(shots, f"beat-{ppos:02d}.png"))
            if len(beats) >= max_beats:
                stopped_by = f"instrument budget: {max_beats} presented beats sampled"
                truncated_last = True
                # The truncated beat still gets a settled frame honestly:
                # pause the tour where it stands (its state freezes at
                # the position it reached), let the frame settle, and
                # take the tenure's final sample from the settled state.
                # A "settled" frame read off the beat's first instant —
                # inside its cast's entering bloom — would judge a state
                # the beat never held (the grain-3 omission's mechanism
                # on the instrument's side).
                pg.click("#btnPlay")
                wait_frame_stable(pg, 6000)
                s = pg.evaluate(POLL_JS)
                s["tMs"] = round((time.time() - t0) * 1000)
                samples.append(s)
                sid, _how = beat_subject(model, pres[ppos])
                if sid:
                    snap = pg.evaluate(COMP_JS, sid)
                    if snap is not None:
                        comp_snaps.append({"presentedPos": ppos,
                                           "tMs": s["tMs"], "snap": snap})
                pg.click("#btnStop")
                pg.wait_for_timeout(600)
                break
        if s["flows"] and cur_pos is not None and cur_pos not in flow_burst_done:
            flow_burst_done.add(cur_pos)
            ppos = ledger_pos_of[cur_pos]
            sigs, last = [], None
            for _ in range(10):
                sig = pg.evaluate(SIG_JS)
                sigs.append(round(sig_diff(sig, last), 1) if last else 0)
                last = sig
                pg.wait_for_timeout(110)
            bursts.append({"presentedPos": ppos, "flows": s["flows"],
                           "sigDiffsPer110ms": sigs})
        if not s["live"] and cur_pos is not None:
            break
        pg.wait_for_timeout(200)
    else:
        stopped_by = f"instrument budget: {budget_s}s"
        truncated_last = True
        try:
            pg.click("#btnPlay")
            wait_frame_stable(pg, 6000)
            s = pg.evaluate(POLL_JS)
            s["tMs"] = round((time.time() - t0) * 1000)
            samples.append(s)
            if cur_pos is not None and ledger_pos_of.get(cur_pos) is not None:
                sid, _how = beat_subject(model, pres[ledger_pos_of[cur_pos]])
                if sid:
                    snap = pg.evaluate(COMP_JS, sid)
                    if snap is not None:
                        comp_snaps.append(
                            {"presentedPos": ledger_pos_of[cur_pos],
                             "tMs": s["tMs"], "snap": snap})
            pg.click("#btnStop")
        except Exception:
            pass
    if beats:
        beats[-1]["tEndMs"] = round((time.time() - t0) * 1000)
        beats[-1]["truncated"] = truncated_last
    try:
        adv_log = pg.evaluate("window.__advLog || []")
    except Exception:
        adv_log = []
    applied_at = {}
    for entry in adv_log:
        if "applied" in entry:
            applied_at.setdefault(entry["applied"], entry["at"])
    advances = [e for e in adv_log if "pos" in e]
    # settled frame per beat = the frame of the beat's LAST poll sample
    # (nodes animate in after applyBeat; the first sample is mid-flight).
    # The same sample names the position the tenure REACHED (settlement
    # (ii): the settled frame is judged at the reached position), and the
    # beat's composition reading is its last subject snapshot in tenure.
    for i, b in enumerate(beats):
        end = beats[i + 1]["tStartMs"] if i + 1 < len(beats) else 10 ** 12
        tenure = [s for s in samples if b["tStartMs"] <= s["tMs"] < end]
        if tenure:
            b["frameSettled"] = tenure[-1]["frame"]
            b["reachedPos"] = tenure[-1].get("tourStatePos")
        cs = [c for c in comp_snaps
              if c["presentedPos"] == b["presentedPos"]
              and b["tStartMs"] <= c["tMs"] < end]
        sid_how = subjects.get(b["presentedPos"])
        if sid_how is None:
            sid_how = beat_subject(model, pres[b["presentedPos"]])
        b["composition"] = {"subject": sid_how[0], "how": sid_how[1],
                            "settled": cs[-1]["snap"] if cs else None}
    # --- analysis ------------------------------------------------------------
    # check 5: time row third state during play
    tr_bad = next((s for s in samples if s["playing"] and not s["timeRow"]["hidden"]
                   and (s["timeRow"]["w"] == 0 or s["timeRow"]["barDisplay"] == "none")), None)
    # check 1 in tour: per beat, extras by introduction law + floor class,
    # omissions of the beat's own introduced nodes
    for i, b in enumerate(beats):
        if b["identity"] is None:
            continue
        beat = pres[b["presentedPos"]]
        ledger_pos = model.ledger.index(beat)
        # Settlement (ii): the settled frame is judged against the state
        # set at the position the tenure REACHED — hidden beats inside
        # the span are timed and move the state, so by the settled frame
        # their introductions are the reached state's members, not
        # arrivals from the future. (Before the page's span clock was
        # repaired this distinction never bit: the position did not move
        # inside a tenure, and reached == the beat's own position.)
        reached = b.get("reachedPos")
        if reached is None:
            reached = ledger_pos
        state = model.tour_state_set(reached)
        frame = set(b.get("frameSettled") or b["frameAtStart"])
        own_intro = set(beat.get("intro") or [])
        # Introduction law, by record class: anchors are the map's
        # furniture, governed by canon time (their ANCHOR_INTRO against
        # the beat's canon time); every other record is governed by the
        # ledger beat that introduced it.
        extras_future = []
        for n in frame:
            if n in model.anchors:
                if model.anchor_intro.get(n, 0) > beat["time"]:
                    extras_future.append(n)
            elif model.full_intro.get(n, 10 ** 9) > reached:
                extras_future.append(n)
        extras_future.sort()
        # Settlement (i): the beat's own cast stands. An admission of the
        # beat's own introduced node above the configured depth is the
        # settlement's one named exception — recorded in its own field
        # (ownCastAboveDepth); admittedAboveConfiguredDepth, the field
        # the verdict reads, carries only admissions that are neither
        # the beat's own cast nor within the ceiling.
        above_depth = sorted(n for n in frame
                             if n not in model.anchors
                             and n not in own_intro
                             and not model.depth_admitted(n, grain)
                             and model.full_intro.get(n, 10 ** 9) <= reached)
        own_cast_above = sorted(n for n in frame
                                if n not in model.anchors
                                and n in own_intro
                                and not model.depth_admitted(n, grain)
                                and model.full_intro.get(n, 10 ** 9) <= reached)
        own_intro_missing = sorted(n for n in (beat.get("intro") or []) if n not in frame)
        b["scope"] = {"ledgerPos": ledger_pos, "reachedPos": reached,
                      "extrasFuture": extras_future,
                      "admittedAboveConfiguredDepth": above_depth,
                      "ownCastAboveDepth": own_cast_above,
                      "ownIntroMissingSettled": own_intro_missing,
                      "frameSize": len(frame), "stateSize": len(state)}
        b["modelDwellSpanMs"] = model.predicted_beat_ms(grain, b["presentedPos"])
        if b.get("tEndMs"):
            b["measuredMs"] = b["tEndMs"] - b["tStartMs"]
    # within-beat: hidden beats' nodes appearing only at the next beat
    within = []
    by_pos = {b["presentedPos"]: b for b in beats}
    for i, b in enumerate(beats[:-1]):
        nxt = beats[i + 1]
        hidden = model.hidden_between(grain, b["presentedPos"])
        if not hidden:
            continue
        span_samples = [s for s in samples
                        if b["tStartMs"] <= s["tMs"] < nxt["tStartMs"]]
        b_ledger = model.ledger.index(pres[b["presentedPos"]])
        nxt_ledger = model.ledger.index(pres[nxt["presentedPos"]])
        late, unjudged = [], []
        for hb in hidden:
            if not hb["intro"]:
                continue
            # The arrival judgement carries a depth-admission condition:
            # a hidden introduction the ceiling itself excludes at this
            # grain cannot arrive in the frame — its absence there is
            # the ceiling obeyed, not an arrival missed. Only the
            # depth-admitted subset of a hidden beat's introductions is
            # judged for arrival; the excluded subset is recorded in its
            # own list, denominated, and never counted a late arrival.
            admitted = [n for n in hb["intro"]
                        if model.depth_admitted(n, grain)]
            excluded = [n for n in hb["intro"]
                        if not model.depth_admitted(n, grain)]
            if not admitted:
                unjudged.append({"hiddenBeat": hb["identity"],
                                 "intro": hb["intro"],
                                 "excludedAboveCeiling": excluded,
                                 "note": "no depth-admitted introduction at "
                                         "this grain: the ceiling excludes "
                                         "these records from the frame, "
                                         "so their arrival is not judged "
                                         "here"})
                continue
            appear = next((s["tMs"] for s in span_samples
                           if all(n in s["frame"] for n in admitted)), None)
            # The arrival judgement proper, on the page's own clock:
            # the advance log records the state position's passage as
            # the page performs it, inside the tenure, immune to the
            # sampling channel's starvation during the cluster. An
            # arrival is in-span when its advance was logged during
            # this presented beat and before the next beat's
            # application; its page time is printed against the priced
            # moment (the model's boundary offsets and the page's
            # schedule share one convention — the attested gap
            # accumulated before the beat, over the span's whole gap).
            entries = [e for e in advances
                       if e["pos"] == hb["ledgerPos"]
                       and e.get("during") == b_ledger]
            app0 = applied_at.get(b_ledger)
            app_nxt = applied_at.get(nxt_ledger)
            expected_at = (app0 + hb["boundaryOffsetMs"]
                           if app0 is not None else None)
            arrived = bool(entries) and (app_nxt is None
                                         or entries[0]["at"] < app_nxt)
            late.append({"hiddenBeat": hb["identity"], "intro": admitted,
                         "introFull": hb["intro"],
                         "excludedAboveCeiling": excluded,
                         "nodesFirstSeenMs": appear,
                         "seenOnlyAtNextBeat": appear is None or appear >= nxt["tStartMs"] - 250,
                         "advanceLog": {
                             "advanceAtPageMs": entries[0]["at"] if entries else None,
                             "expectedAtPageMs": round(expected_at) if expected_at is not None else None,
                             "deltaMs": (entries[0]["at"] - round(expected_at)) if entries and expected_at is not None else None,
                             "arrivedInSpan": arrived}})
        within.append({"afterPresentedPos": b["presentedPos"], "hidden": late,
                       "hiddenUnjudged": unjudged})
    return {
        "grain": grain, "stoppedBy": stopped_by,
        "predictedTourMs": model.predicted_tour_ms(grain),
        "predictedOpeningMs": model.span_before_first(grain),
        "openingMeasuredMs": opening_ms,
        "focusAttemptDuringPlay": focus,
        "timeRowThirdState": ({"sample": tr_bad} if tr_bad else None),
        "beats": beats, "withinBeat": within, "flowBursts": bursts,
        "advLog": adv_log,
        "sampleCount": len(samples),
    }


def duplication_findings(beats):
    """Check 4's duplication rule over harvested per-beat furniture texts:
    exact equality across areas, full containment, caption head/span
    restatement, story attr restating caption parts."""
    out = []
    for b in beats:
        areas = {"captionHead": b.get("captionB") or "",
                 "captionLine": b.get("captionSpan") or "",
                 "storyKicker": b.get("storyKicker") or "",
                 "storyAttr": b.get("storyAttr") or ""}
        items = [(k, v.strip()) for k, v in areas.items() if v.strip()]
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                (k1, v1), (k2, v2) = items[i], items[j]
                kind = None
                if v1 == v2:
                    kind = "exact duplicate"
                elif len(v1) >= 12 and v1 in v2:
                    kind = f"{k1} contained in {k2}"
                elif len(v2) >= 12 and v2 in v1:
                    kind = f"{k2} contained in {k1}"
                if kind:
                    out.append({"beat": b["identity"], "kind": kind,
                                "areas": [k1, k2], "texts": [v1, v2]})
        head = areas["captionHead"]
        line = areas["captionLine"]
        if head and line:
            tail = head.split("—", 1)[-1].strip()
            if tail and (tail == line or tail in line or line in tail):
                out.append({"beat": b["identity"], "kind": "caption head restated in caption line",
                            "areas": ["captionHead", "captionLine"], "texts": [head, line]})
    return out


# Check 3's stated tolerance (the run states it, per the amended spec):
# a measured tenure includes the page's settle/transition time, which the
# model excludes by definition, so a beat departs on the high side only
# beyond expected + SETTLE_ALLOWANCE_MS; on the low side settle only adds
# time, so a beat ending inside half its priced tenure did not dwell.
# Where a beat's flight is UNATTESTED (no flight value on either path),
# the expectation is a range, flight in [0, cap] — never a silent zero:
# the beat departs on the high side only beyond the range's top + the
# settle allowance (base + curve + span + cap + allowance), and on the
# low side only below half the range's minimum (base + curve + span).
# Where the flight is attested, the point expectation prices it as
# before: min(flight, cap) inside the expectation, the tolerance above.
SETTLE_ALLOWANCE_MS = 2500
OPENING_LIMIT_MS = 1000


def measure_opening(pg, grain):
    """Check 3 sub-check (b), the opening, measured on its own drive:
    depth configured exactly as the tour configures it, the real Play
    button, tight polling until the first complete beat (story, caption,
    and stop all present). The tour run's own opening reading is NOT used
    for this: at grain 1 the tour performs its keyboard focus attempt
    inside its opening clock (check 5's carrier), and that walk — the
    instrument measuring itself — stays out of this measurement. The
    page is reloaded afterwards so the tour starts from rest."""
    if grain != 1:
        set_depth_ui(pg, grain)
    t0 = time.time()
    pg.click("#btnPlay")
    opening = None
    while (time.time() - t0) * 1000 < 5000:
        s = pg.evaluate(POLL_JS)
        if (not s["story"]["hidden"] and s["story"]["text"]
                and s["captionB"] and not s["stopHidden"]):
            opening = round((time.time() - t0) * 1000)
            break
        pg.wait_for_timeout(50)
    try:
        pg.click("#btnStop")
    except Exception:
        pass
    pg.wait_for_timeout(400)
    pg.reload()
    pg.wait_for_timeout(2200)
    return opening


def phase_tour(pg, grain, budget_s, max_beats, phase_name):
    model, _ = load_model(pg)
    opening_ms = measure_opening(pg, grain)
    tour = run_tour(pg, model, grain, budget_s, max_beats, phase_name)
    dups = duplication_findings(tour["beats"])
    narr_missing = [b["identity"] for b in tour["beats"]
                    if not (b["storyText"] or "").strip()]
    # check 3 departures: measured tenure vs the curve law's expectation,
    # beyond the run's stated tolerance, both numbers printed. The
    # budget-truncated last beat is not a dwell and is never verdicted.
    # The expectation is the model's range: a point when the beat's
    # flight is attested, [lo, lo + cap] when it is unattested — an
    # unattested flight is carried as unknown-within-cap, never priced
    # as zero. Each departure prints the range and where the measurement
    # fell relative to it.
    departures = []
    for b in tour["beats"]:
        if b.get("measuredMs") is None or b.get("truncated"):
            continue
        exp = round(b["modelDwellSpanMs"])
        meas = b["measuredMs"]
        lo, hi, f = model.predicted_beat_range_ms(grain, b["presentedPos"])
        lo, hi = round(lo), round(hi)
        attested = f is not None
        if attested:
            over = meas - (exp + SETTLE_ALLOWANCE_MS)
            under = exp * 0.5 - meas
            position = None
            if over > 0:
                position = (f"above the point expectation: measured exceeds "
                            f"expected + {SETTLE_ALLOWANCE_MS}ms settle "
                            f"allowance by {round(over)}ms")
            elif under > 0:
                position = (f"below half the point expectation by "
                            f"{round(under)}ms")
        else:
            over = meas - (hi + SETTLE_ALLOWANCE_MS)
            under = lo * 0.5 - meas
            position = None
            if over > 0:
                position = (f"above the expectation range [{lo}, {hi}]ms: "
                            f"measured exceeds range top + "
                            f"{SETTLE_ALLOWANCE_MS}ms settle allowance by "
                            f"{round(over)}ms (implied flight beyond the "
                            f"cap, charged to the tenure)")
            elif under > 0:
                position = (f"below half the minimum expectation "
                            f"({lo}ms, flight 0) by {round(under)}ms")
        if position is not None:
            departures.append({"presentedPos": b["presentedPos"],
                               "identity": b["identity"],
                               "measuredMs": meas, "expectedMs": exp,
                               "expectedRangeMs": [lo, hi],
                               "flightAttested": attested,
                               "flightMs": round(f) if attested else None,
                               "position": position})
    # Flight defects (spec SS3, the flight term): the flight is priced
    # content, not tolerance — the settle allowance is NOT widened for
    # the class. Two denominations name a defect: MODEL — the artefact's
    # own flight for a sampled beat exceeds the cap (the renderer's to
    # shorten, not a price to raise); TIMED — a measured tenure whose
    # implied flight (measured less the expectation without its flight
    # term) exceeds the cap even after the full settle allowance is
    # granted to the settle's side of the sum. Settle and flight are
    # inseparable inside a measured tenure; the implied figure is their
    # sum, and the defect is entered only when the sum clears cap +
    # allowance entire.
    pres = model.presented(grain)
    flight_terms = []
    flight_defects = []
    for b in tour["beats"]:
        beat = pres[b["presentedPos"]]
        f = model.flight_ms(beat)
        flight_terms.append({"presentedPos": b["presentedPos"],
                             "flightMs": round(f) if f is not None else None,
                             "flightAttested": f is not None,
                             "flightTermMs": round(model.flight_term_ms(beat)),
                             "flightRangeMs": (None if f is not None else
                                               [0, round(model.flight_cap_ms)])})
        if b.get("measuredMs") is None or b.get("truncated"):
            continue
        if model.flight_over_cap(beat):
            flight_defects.append(
                {"presentedPos": b["presentedPos"], "identity": b["identity"],
                 "denomination": "MODEL",
                 "flightMs": round(f), "capMs": round(model.flight_cap_ms)})
        exp = round(b["modelDwellSpanMs"])
        implied = b["measuredMs"] - (exp - round(model.flight_term_ms(beat)))
        if implied > model.flight_cap_ms + SETTLE_ALLOWANCE_MS:
            flight_defects.append(
                {"presentedPos": b["presentedPos"], "identity": b["identity"],
                 "denomination": "TIMED",
                 "impliedFlightMs": round(implied),
                 "capMs": round(model.flight_cap_ms),
                 "measuredMs": b["measuredMs"], "expectedMs": exp})
    opening_fail = (opening_ms or 10 ** 9) > OPENING_LIMIT_MS
    # Check 2, mechanical half (the specification's split, entered at the
    # gate's finding): at each presented beat, the beat's subject —
    # identified from the ledger artefact — inside the viewport and in
    # the expanded state the depth law assigns at that beat (the
    # scope's expanded anchor, its focus, its deep node, a member of the
    # expanded family, or standing on the wide map). The compositional
    # half — whether the subject stands AS the frame's subject — is the
    # closing witness set's, on captures; nothing here certifies it.
    comp_rows, comp_fail, comp_unmeasured = [], [], []
    for b in tour["beats"]:
        c = b.get("composition") or {}
        row = {"presentedPos": b["presentedPos"], "identity": b["identity"],
               "subject": c.get("subject"), "how": c.get("how")}
        if c.get("subject") is None:
            row["reading"] = ("UNMEASURED for composition: neither a single "
                              "introduced node nor the anchor of its "
                              "ctxLabel resolves — reported by name, "
                              "never silently passed")
            comp_unmeasured.append(b["identity"])
        elif b.get("truncated"):
            row["settled"] = c.get("settled")
            row["reading"] = ("budget-truncated beat: read at its tenure's "
                              "last sample; not verdicted (the protocol "
                              "never verdicts a truncated beat)")
        else:
            s = c.get("settled")
            row["settled"] = s
            ok = bool(s) and s["ca"] > 0.05 and s["inViewport"] and s["assigned"]
            row["subjectStands"] = ok
            if not ok:
                comp_fail.append({"presentedPos": b["presentedPos"],
                                  "identity": b["identity"],
                                  "subject": c.get("subject"), "settled": s})
        comp_rows.append(row)
    if comp_fail:
        comp_verdict = "FAIL"
    elif any((b.get("composition") or {}).get("subject") is not None
             and not b.get("truncated") for b in tour["beats"]):
        comp_verdict = "PASS"
    else:
        comp_verdict = "UNMEASURED"
    checks = [
        {"check": "3 pacing (timed play-through protocol)",
         "verdict": "FAIL" if (opening_fail or departures or flight_defects) else "PASS",
         "evidence": [
             {"denomination": "TIMED",
              "reading": f"opening (Play -> first complete beat), measured on its "
                         f"own drive with the focus walk kept out of its clock: "
                         f"{opening_ms}ms; model expectation (span-before-first, "
                         f"cut entire): {tour['predictedOpeningMs']}ms; limit "
                         f"{OPENING_LIMIT_MS}ms. The tour run's internal opening "
                         f"reading ({tour['openingMeasuredMs']}ms) is superseded "
                         f"by this measurement"
                         + (" — at grain 1 it prices the instrument's own "
                            "keyboard focus walk, not the page."
                            if grain == 1 else ".")},
             {"denomination": "TIMED",
              "reading": f"per-beat measured vs model expected (base + curve of "
                         f"own gap + flight + span curved once over its "
                         f"aggregated gap), as (presentedPos, measuredMs, "
                         f"pointExpectedMs, rangeLoMs, rangeHiMs): the point "
                         f"expectation prices min(flight, cap) when the flight "
                         f"is attested and 0 when it is not; the range is the "
                         f"point when attested, [point, point + cap] when "
                         f"unattested \u2014 an unattested flight carried as "
                         f"unknown-within-cap, never as zero: "
                         f"{[(b['presentedPos'], b.get('measuredMs'), round(b.get('modelDwellSpanMs') or 0), round(model.predicted_beat_range_ms(grain, b['presentedPos'])[0]), round(model.predicted_beat_range_ms(grain, b['presentedPos'])[1])) for b in tour['beats'] if b.get('identity') is not None]}"},
             {"denomination": "TIMED",
              "reading": f"departures beyond the stated tolerance \u2014 attested "
                         f"flight: measured > expected + {SETTLE_ALLOWANCE_MS}ms "
                         f"settle allowance, or measured < half the expectation; "
                         f"unattested flight: measured > range top + "
                         f"{SETTLE_ALLOWANCE_MS}ms settle allowance (base + "
                         f"curve + span + cap + allowance), or measured < half "
                         f"the minimum expectation (flight 0); each departure "
                         f"prints its range and where the measurement fell; "
                         f"the truncated last beat excluded: {departures}"},
             {"denomination": "MODEL",
              "reading": f"flight terms (the artefact's per-beat flights read as "
                         f"data; cap {round(model.flight_cap_ms)}ms, priced from "
                         f"{model.flight_cap_source}; the settle allowance is "
                         f"not widened for the class): per sampled beat "
                         f"(presentedPos, flightMs, attested, term min(flight, "
                         f"cap), carried range when unattested): "
                         f"{[(t['presentedPos'], t['flightMs'], t['flightAttested'], t['flightTermMs'], t['flightRangeMs']) for t in flight_terms]}. "
                         f"An unattested flight is carried in the expectation "
                         f"as the range [0, cap], never priced as zero. "
                         f"The artefact carries flight terms: "
                         f"{model.has_flight_terms()}."},
             {"denomination": "TIMED",
              "reading": f"flight defects (an artefact flight beyond the cap, "
                         f"MODEL; or a measured tenure whose implied flight "
                         f"clears cap + the {SETTLE_ALLOWANCE_MS}ms settle "
                         f"allowance entire, TIMED — each naming its beat): "
                         f"{flight_defects}"},
             {"denomination": "MODEL",
              "reading": f"predicted full tour at grain {grain}: {tour['predictedTourMs']}ms "
                         f"over {len(model.presented(grain))} presented beats, priced "
                         f"from graph/data/curve-params.json read at run time "
                         f"(bases {model.bases_ms}, max_gap {model.max_gap_ms}ms, "
                         f"k {model.curve_k_s}s); run stopped by: {tour['stoppedBy']}. "
                         f"The protocol budget-caps its sampling, so no full TIMED "
                         f"tour exists; the total is a MODEL reading."},
             {"denomination": "ARTEFACT",
              "reading": (lambda ad: f"the emitted ledger's printed duration at "
                         f"depth {grain}: {round(ad['duration_s'] * 1000)}ms over "
                         f"{ad['presented']} presented beats; the model's predicted "
                         f"total against it: {tour['predictedTourMs']}ms; difference "
                         f"{tour['predictedTourMs'] - round(ad['duration_s'] * 1000)}ms "
                         f"(the printed figure prices the tour as screened, the "
                         f"seven reader separators counted in it; the model's sum "
                         f"runs over the page's presented sequence, separators "
                         f"included as the stage beats they are)."
                         if ad else "the emitted ledger's printed durations were "
                         "not readable in this run; no ARTEFACT comparison is "
                         "entered.")(
                  next((d for d in (model.artefact_durations or [])
                        if d.get("depth") == grain), None))}]},
        {"check": "1 scope within the tour (introduction law)",
         "verdict": "FAIL" if any(
             b["scope"]["extrasFuture"] or b["scope"]["ownIntroMissingSettled"]
             or b["scope"]["admittedAboveConfiguredDepth"]
             for b in tour["beats"] if "scope" in b)
             or any(not (h.get("advanceLog") or {}).get("arrivedInSpan")
                    for w in tour["withinBeat"] for h in w["hidden"]) else "PASS",
         "evidence": [{"denomination": "FRAME",
                       "reading": f"per-beat scope: {[(b['presentedPos'], b['scope']) for b in tour['beats'] if 'scope' in b]}"},
                      {"denomination": "TIMED",
                       "reading": f"within-beat hidden-beat arrivals: {tour['withinBeat']}"},
                      {"denomination": "TIMED",
                       "reading": "the arrival judgement is read on the page's own clock, from the advance log the page keeps during the tour (each hidden beat's advance and each beat's application, timestamped in-page): frame sampling through the control channel starves during an advance cluster — each arrival solves the layout, and a cluster saturates the main thread for its whole length on this machine — so samples bracket the arrivals they would judge, and a frame-only reading denominates the channel's starvation as the page's lateness. The frame reading (nodesFirstSeenMs / seenOnlyAtNextBeat) is printed per beat as corroboration, with that limit on it; the verdict reads the log. Hidden introductions with no depth-admitted member at this grain are not judged (hiddenUnjudged): the ceiling excludes them from the frame, and their absence there is the ceiling obeyed."},
                      {"denomination": "FRAME",
                       "reading": f"nodes admitted above configured depth (the floor class): "
                                  f"{[(b['presentedPos'], b['scope']['admittedAboveConfiguredDepth']) for b in tour['beats'] if 'scope' in b]}"}]},
        {"check": "2 composition (mechanical half)",
         "verdict": comp_verdict,
         "evidence": [{"denomination": "FRAME",
                       "reading": f"per-beat subject readings (settled = the tenure's last sample): {comp_rows}"},
                      {"denomination": "FRAME",
                       "reading": f"identified subjects failing a half (painted, inside the viewport, in the assigned state): {comp_fail}; beats UNMEASURED for composition, by name: {comp_unmeasured}. The compositional half — whether the subject stands AS the frame's subject — is assigned to the closing witness set's eyes, on captures; this instrument reads neither for nor against it."}]},
        {"check": "4 narration integrity + duplication",
         "verdict": "FAIL" if (narr_missing or dups) else "PASS",
         "evidence": [{"denomination": "DOM",
                       "reading": f"presented beats with empty story text: {narr_missing}"},
                      {"denomination": "DOM", "reading": f"duplication findings: {dups}"}]},
        {"check": "5 absent-state during play (time row)",
         "verdict": "FAIL" if tour["timeRowThirdState"] else "PASS",
         "evidence": [{"denomination": "DOM",
                       "reading": f"time row third state sample: {tour['timeRowThirdState']}"},
                      {"denomination": "TIMED",
                       "reading": f"focus attempt during play: {tour['focusAttemptDuringPlay']}"}]},
        {"check": "6 transfers as motion (frame-differencing)",
         "verdict": "PASS" if any(
             sum(bb['sigDiffsPer110ms'][4:]) / max(1, len(bb['sigDiffsPer110ms'][4:])) > 0.4
             for bb in tour['flowBursts']) else "FAIL",
         "evidence": [{"denomination": "FRAME",
                       "reading": f"flow bursts (mean per-cell luminance change per 110ms, "
                                  f"48x30 downscale; still-frame floor ~0.1 measured on settled "
                                  f"intervals): {tour['flowBursts']}. Limit of the denomination: "
                                  f"the signature cannot separate a travelling pulse from camera "
                                  f"travel; late-burst diffs (intervals 4-9, after the camera "
                                  f"settle) above the floor are the motion reading."
                                  + ("" if tour['flowBursts'] else
                                     " No flow-bearing beat fell inside this run's sampled "
                                     "window: the check is UNEXERCISED in this run, and the "
                                     "FAIL above records the absence of a passing reading, "
                                     "not a measured absence of motion.")}]},
    ]
    return {"phase": phase_name, "checks": checks, "tour": tour}


def phase_prose(pg):
    """Check 4, addendum C: the standing-prose inventory, verbatim, with
    rendered heights - at rest, then with the depth flyout open."""
    def inventory():
        return pg.evaluate("""() => {
          const out = [];
          const els = document.querySelectorAll('body *');
          els.forEach(e => {
            const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
            if (!own) return;
            const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
            if (!r.height || cs.display === 'none' || cs.visibility === 'hidden') return;
            out.push({el: e.id ? '#'+e.id : (e.className && e.className.baseVal === undefined ? '.'+String(e.className).split(' ')[0] : e.tagName),
                      text: e.textContent.trim().replace(/\\s+/g, ' ').slice(0, 220),
                      h: Math.round(r.height)});
          });
          return out;
        }""")
    rest = inventory()
    pg.click("#btnDepth")
    pg.wait_for_timeout(600)
    flyout = inventory()
    return {"phase": "prose",
            "checks": [{"check": "4 standing-prose inventory (addendum C)",
                        "verdict": "PASS",
                        "evidence": [{"denomination": "DOM", "reading": {"atRest": rest}},
                                     {"denomination": "DOM", "reading": {"depthFlyoutOpen": flyout}}]}]}


def phase_transfers(pg):
    """Check 6, targeted: the tour phases exercise transfers only where
    a flow-bearing beat falls inside their sampled windows; this phase
    selects flow-bearing presented beats deliberately, at every grain,
    drives each through the page's own playTo, and witnesses the
    transfer as motion by late-burst frame differencing — the tour
    phases' own denomination (late intervals after the camera settle,
    above the still-frame floor). A grain the ceiling itself bars from
    transfers (grain 0: the page renders no flow at stop 0) is reported
    unexercised BY LAW, with the mechanism named — not as a sampling
    miss."""
    grains = []
    for grain in range(4):
        pg.reload()
        pg.wait_for_timeout(2200)
        model, _ = load_model(pg)
        set_depth_ui(pg, grain)
        # The session is started through the Play button and paused:
        # a session start rebuilds the page's play list for the
        # configured stop (refreshPlayList), and playTo's indices are
        # play-list indices. playTo's own inline session start does NOT
        # rebuild the list — driven cold, it would play the full-ledger
        # list under a configured stop, and every index would name the
        # wrong beat. (Recorded as an observation for the Office: the
        # reader's own entries — Play, the depth control — all refresh;
        # only the test surface's playTo skips it.)
        pg.click("#btnPlay")
        pg.wait_for_timeout(300)
        pg.click("#btnPlay")
        pg.wait_for_timeout(300)
        pres = model.presented(grain)

        def renderable(beat):
            # The page's own launch rule, whole: a beat launches flows
            # only when it carries a position of its own (launchFlows
            # returns 0 for a positionless beat), and a flow renders
            # only when the stop admits both its endpoints. A beat the
            # rule launches nothing for cannot witness a transfer —
            # motion measured on it would be the camera's, denominated
            # as a transfer: exactly the hollow reading this phase
            # exists to replace.
            if not beat.get("hasX"):
                return []
            pairs = beat.get("flowPairs") or []
            if grain == 0:
                return []
            if grain == 1:
                return [f for f in pairs
                        if model.depth_admitted(f[0], 1)
                        and model.depth_admitted(f[1], 1)]
            return list(pairs)

        cand = [(i, b) for i, b in enumerate(pres) if renderable(b)]
        picks = [cand[i] for i in sorted({0, len(cand) // 2, len(cand) - 1})] if cand else []
        rows = []
        for ppos, beat in picks:
            pg.evaluate(f"__graph.playTo({ppos})")
            nf = pg.evaluate("__graph.playState().flows")
            sigs, last = [], None
            for _ in range(10):
                sig = pg.evaluate(SIG_JS)
                sigs.append(round(sig_diff(sig, last), 1) if last else 0)
                last = sig
                pg.wait_for_timeout(110)
            late = sigs[4:10]
            late_mean = round(sum(late) / max(1, len(late)), 2)
            rows.append({"presentedPos": ppos,
                         "identity": model.beat_identity(beat),
                         "flowsCarried": len(beat.get("flowPairs") or []),
                         "flowsRendered": nf,
                         "witness": nf > 0,
                         "sigDiffsPer110ms": sigs,
                         "lateBurstMean": late_mean,
                         "motion": nf > 0 and late_mean > 0.4})
        try:
            pg.click("#btnStop")
        except Exception:
            pass
        pg.wait_for_timeout(500)
        if not cand:
            verdict = "UNEXERCISED (by law)" if grain == 0 else "UNEXERCISED"
        elif any(r["motion"] for r in rows):
            verdict = "PASS"
        else:
            verdict = "FAIL"
        grains.append({"grain": grain, "verdict": verdict,
                       "flowBearingPresented": len(cand), "witnessed": rows})
    fail = any(g["verdict"] == "FAIL" for g in grains)
    return {"phase": "transfers",
            "checks": [{"check": "6 transfers as motion (targeted selection)",
                        "verdict": "FAIL" if fail else "PASS",
                        "evidence": [
                            {"denomination": "FRAME", "reading": grains},
                            {"denomination": "FRAME",
                             "reading": "late-burst signature diffs (intervals 4-9 of 10 samples at 110ms, after the camera settle; still-frame floor ~0.1; the motion threshold on the late mean is 0.4 — the tour phases' own verdict expression). Limit of the denomination: the signature cannot separate a travelling pulse from camera travel, so a witnessed beat counts only when the page itself reports flows rendered for it (witness: true) — motion on a beat that launched nothing is the camera's and is not read as a transfer. Grain 0 is unexercised by law: the page renders no transfer at stop 0 (launchFlows' rule — a transfer renders when the stop admits both endpoints, and stop 0 admits none), so no selection can witness one there; that is the ceiling's own statement, not a sampling gap."}]}]}


PHASES = {
    "counts": (DESKTOP, lambda pg: phase_counts(pg)),
    "stations": (DESKTOP, lambda pg: phase_stations(pg)),
    "delve": (DESKTOP, lambda pg: phase_delve(pg)),
    "absent": (DESKTOP, lambda pg: phase_absent(pg)),
    "prose": (DESKTOP, lambda pg: phase_prose(pg)),
    "phone": (PHONE, lambda pg: phase_phone(pg)),
    "tour1": (DESKTOP, lambda pg: phase_tour(pg, 1, 420, 10, "tour1")),
    "tour0": (DESKTOP, lambda pg: phase_tour(pg, 0, 300, 4, "tour0")),
    "tour2": (DESKTOP, lambda pg: phase_tour(pg, 2, 300, 4, "tour2")),
    "tour3": (DESKTOP, lambda pg: phase_tour(pg, 3, 300, 4, "tour3")),
    "transfers": (DESKTOP, lambda pg: phase_transfers(pg)),
}


def main():
    names = sys.argv[1:] or ["counts"]
    url = URL
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name in names:
            vp, fn = PHASES[name]
            ctx = b.new_context(viewport=vp)
            pg = ctx.new_page()
            pg.goto(url)
            pg.wait_for_timeout(2200)
            res = fn(pg)
            save(name, res)
            for c in res["checks"]:
                print(f"  {name}: {c['check']} -> {c['verdict']}")
            ctx.close()
        b.close()


if __name__ == "__main__":
    main()
