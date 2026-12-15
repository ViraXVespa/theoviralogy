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
  phases: counts stations delve absent phone tour1 tour0 tour2 tour3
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
  anchors: FAMILY.map(a => ({id:a.id, children:a.children.slice()}))
           .concat([{id:A_CONV.id, children:A_CONV.children.slice()}]),
  anchorIntro: ANCHOR_INTRO,
  pageStamps: Object.fromEntries(__graph.timeState().stamps.map(s => [s.id, s])),
  edges: EDGES.map(e => ({a:e.a, b:e.b, kind:e.kind})),
  ledger: LEDGER.map(e => ({sess:e.sess, stage:e.stage, time:e.time, kind:e.kind,
    label:e.label, ctxLabel:e.ctxLabel, intro:(e.intro||[]).slice(),
    flows:(e.flows||[]).length, halo:e.halo||null, hasX: !!e.x,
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
    return Model(data), data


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
    the frame. Omissions = the expanded anchor's own time-passing children
    (and, for A-GC, its relations once their amendment has applied)."""
    model, _ = load_model(pg)
    pg.evaluate("__graph.setTime(2)")
    set_depth_ui(pg, 3)
    wait_frame_stable(pg)
    rows = []

    def assess(label, frame, expected_subset):
        extras = sorted(n for n in frame
                        if model.stamps.get(n, {}).get("tIntro", 99) > 2)
        missing = sorted(expected_subset - frame)
        rows.append({"state": label, "extrasAfterStation": extras,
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
        assess(f"expand {aid}", frame, kids | {aid})
    pg.evaluate("__graph.collapse()")
    wait_frame_stable(pg)
    pg.evaluate("__graph.focus('c1')")
    frame = wait_frame_stable(pg)
    assess("focus c1 (a crux)", frame, {"c1"})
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
            pg.click("#btnStop")
        except Exception:
            pass
    if beats:
        beats[-1]["tEndMs"] = round((time.time() - t0) * 1000)
        beats[-1]["truncated"] = truncated_last
    # settled frame per beat = the frame of the beat's LAST poll sample
    # (nodes animate in after applyBeat; the first sample is mid-flight)
    for i, b in enumerate(beats):
        end = beats[i + 1]["tStartMs"] if i + 1 < len(beats) else 10 ** 12
        tenure = [s for s in samples if b["tStartMs"] <= s["tMs"] < end]
        if tenure:
            b["frameSettled"] = tenure[-1]["frame"]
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
        state = model.tour_state_set(ledger_pos)
        frame = set(b.get("frameSettled") or b["frameAtStart"])
        # Introduction law, by record class: anchors are the map's
        # furniture, governed by canon time (their ANCHOR_INTRO against
        # the beat's canon time); every other record is governed by the
        # ledger beat that introduced it.
        extras_future = []
        for n in frame:
            if n in model.anchors:
                if model.anchor_intro.get(n, 0) > beat["time"]:
                    extras_future.append(n)
            elif model.full_intro.get(n, 10 ** 9) > ledger_pos:
                extras_future.append(n)
        extras_future.sort()
        above_depth = sorted(n for n in frame
                             if n not in model.anchors
                             and not model.depth_admitted(n, grain)
                             and model.full_intro.get(n, 10 ** 9) <= ledger_pos)
        own_intro_missing = sorted(n for n in (beat.get("intro") or []) if n not in frame)
        b["scope"] = {"ledgerPos": ledger_pos, "extrasFuture": extras_future,
                      "admittedAboveConfiguredDepth": above_depth,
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
        late = []
        for hb in hidden:
            if not hb["intro"]:
                continue
            appear = next((s["tMs"] for s in span_samples
                           if all(n in s["frame"] for n in hb["intro"])), None)
            late.append({"hiddenBeat": hb["identity"], "intro": hb["intro"],
                         "nodesFirstSeenMs": appear,
                         "seenOnlyAtNextBeat": appear is None or appear >= nxt["tStartMs"] - 250})
        within.append({"afterPresentedPos": b["presentedPos"], "hidden": late})
    return {
        "grain": grain, "stoppedBy": stopped_by,
        "predictedTourMs": model.predicted_tour_ms(grain),
        "predictedOpeningMs": model.span_before_first(grain),
        "openingMeasuredMs": opening_ms,
        "focusAttemptDuringPlay": focus,
        "timeRowThirdState": ({"sample": tr_bad} if tr_bad else None),
        "beats": beats, "withinBeat": within, "flowBursts": bursts,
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


def phase_tour(pg, grain, budget_s, max_beats, phase_name):
    model, _ = load_model(pg)
    tour = run_tour(pg, model, grain, budget_s, max_beats, phase_name)
    dups = duplication_findings(tour["beats"])
    narr_missing = [b["identity"] for b in tour["beats"]
                    if not (b["storyText"] or "").strip()]
    checks = [
        {"check": "3 pacing (timed play-through protocol)",
         "verdict": "FAIL" if (tour["openingMeasuredMs"] or 0) > 1000 else "PASS",
         "evidence": [
             {"denomination": "TIMED",
              "reading": f"opening (Play -> first complete beat): measured "
                         f"{tour['openingMeasuredMs']}ms; model span-before-first "
                         f"{tour['predictedOpeningMs']}ms"},
             {"denomination": "TIMED",
              "reading": f"per-beat measured vs model dwell+span: "
                         f"{[(b['presentedPos'], b.get('measuredMs'), b.get('modelDwellSpanMs')) for b in tour['beats']]}"},
             {"denomination": "MODEL",
              "reading": f"predicted full tour at grain {grain}: {tour['predictedTourMs']}ms "
                         f"over {len(model.presented(grain))} presented beats; run stopped by: {tour['stoppedBy']}"}]},
        {"check": "1 scope within the tour (introduction law)",
         "verdict": "FAIL" if any(
             b["scope"]["extrasFuture"] or b["scope"]["ownIntroMissingSettled"]
             or b["scope"]["admittedAboveConfiguredDepth"]
             for b in tour["beats"] if "scope" in b)
             or any(all(h["seenOnlyAtNextBeat"] for h in w["hidden"] if h["intro"])
                    and any(h["intro"] for h in w["hidden"])
                    for w in tour["withinBeat"]) else "PASS",
         "evidence": [{"denomination": "FRAME",
                       "reading": f"per-beat scope: {[(b['presentedPos'], b['scope']) for b in tour['beats'] if 'scope' in b]}"},
                      {"denomination": "TIMED",
                       "reading": f"within-beat hidden-beat arrivals: {tour['withinBeat']}"},
                      {"denomination": "FRAME",
                       "reading": f"nodes admitted above configured depth (the floor class): "
                                  f"{[(b['presentedPos'], b['scope']['admittedAboveConfiguredDepth']) for b in tour['beats'] if 'scope' in b]}"}]},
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
