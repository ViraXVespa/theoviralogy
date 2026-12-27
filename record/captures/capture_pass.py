#!/usr/bin/env python3
"""THE CAPTURE PASS — the graph's standing witness (Session 8, pair 30, Act 2).

A standing, repeatable capture of the theoviralogy graph's tour AS RENDERED:
every step of every depth stop's tour, captured at its step, bound to a named
HEAD, indexed to the ledger. Rendered by the same code path the live tour
serves: the page's own stepping surface (applyStep — the beat slider's call)
after __graph.playTo(0) and __graph.setDepth(stop); each step settled via the
page's own settle (nodes snapped, camera snapped to its target, drawn) before
the screenshot is taken.

Evidentiary class (stated on the set's face): captures verify STRUCTURE and
LEGIBILITY — what stands on each step, whole, readable, in order. They witness
nothing about motion as experienced and nothing about engagement; animation is
denominated on each step's record from the tour's own data and standing state,
not claimed from the pixels.

Usage:
  capture_pass.py --wt <worktree> --out <set-dir>
The HEAD is read from the worktree itself (git rev-parse HEAD) and bound into
the set. The set is proved complete against the live tour before this script
exits: per stop, captured steps == the tour's own step count, and the steps'
beat IDs cover the page's presented set exactly once, in order. A sampled
correspondence re-verification (both directions) re-applies sampled live steps
and compares their rendered texts against the captured records.
"""
import argparse, json, os, socket, subprocess, sys, time
from datetime import datetime, timezone
from playwright.sync_api import sync_playwright

CAPTURE_JS = r"""(ord) => {
  const steps = computeSteps(); const s = steps[ord];
  applyStep(ord, false);
  window.__graph.settle();
  if (typeof view !== 'undefined' && typeof viewT !== 'undefined') {
    view.x = viewT.x; view.y = viewT.y; view.k = viewT.k; }
  window.__graph.tick(2);
  const beats = [];
  for (let j = s.beat; j <= s.last; j++) beats.push(BEATS[j]);
  const el = id => document.getElementById(id);
  const txt = id => { const e = el(id); return e ? {hidden: !!e.hidden, text: e.textContent} : null; };
  const rosterEl = el('storyRoster');
  const roster = (rosterEl && !rosterEl.hidden)
    ? [...rosterEl.children].map(r => ({
        fidx: r.querySelector('.fidx') ? r.querySelector('.fidx').textContent : null,
        ftext: r.querySelector('.ftext') ? r.querySelector('.ftext').textContent : null }))
    : null;
  const ps = window.__graph.playState();
  /* animation denominations: from the tour's own data and standing state.
     The capture is the step's SETTLED rendered state; these name the
     animation the step's tenure carries, in the build's own classes. */
  const anim = [];
  const flowsN = beats.reduce((a, e) => a + ((e.flows || []).length), 0);
  const introN = beats.reduce((a, e) => a + ((e.intro || []).length), 0);
  const recN = beats.filter(e => e.custody === 'transcript-recovered').length;
  const flightS = beats.reduce((a, e) => Math.max(a, e.flight_s || 0), 0);
  if (s.frame) anim.push('frame arrival — members stand together from the frame\'s arrival; in-place life');
  if (flowsN) anim.push('flow arcs (launched flows: ' + flowsN + ')');
  if (flightS) anim.push('camera flight (flight_s ' + flightS + ')');
  if (introN) anim.push('introductions — camera frames the neighbourhood (' + introN + ' introduced)');
  if (recN) anim.push('arrival rings — transcript-recovered cast (' + recN + ' beat(s))');
  if (ps.stepDown) anim.push('step-down span crossing');
  if (ps.recess) anim.push('recess play');
  if (ps.pair) anim.push('correction-pair rewind-and-replay');
  if (ps.cascade) anim.push('canonization cascade (' + ps.cascade + ')');
  if (ps.acted) anim.push('acted moment (' + ps.acted + ')');
  if (ps.act) anim.push('the Author\'s act (' + ps.act + ')');
  return {
    ord: ord, beatIdx: s.beat, lastIdx: s.last,
    beatIds: beats.map(e => e.id),
    kind: s.frame ? 'frame' : 'beat',
    frame: s.frame ? {
      denomId: s.frame.denomId, denomKind: s.frame.kind, label: s.frame.label,
      members: s.frame.members.map(mi => BEATS[mi].id),
      ordinals: s.frame.ordinals, spanS: s.frame.spanS,
      totalMembers: s.frame.totalMembers, dwellMs: s.frame.dwellMs,
      shareMs: s.frame.shareMs, readMs: s.frame.readMs, readBound: s.frame.readBound,
      gate: s.frame.gate ? {commits: s.frame.gate.commits,
        extracted: s.frame.gate.extracted.map(v => v.beat)} : null,
      stretchEvents: (s.frame.stretchEv || []).map(ev => ev.beat)
    } : null,
    card: {
      cardHidden: el('storycard').hidden, cardClass: el('storycard').className,
      kicker: txt('storyKicker'), text: txt('storyText'), attr: txt('storyAttr'),
      denom: txt('storyDenom'), roster: roster,
      proc: txt('storyProc'), fracture: txt('storyFracture'),
      recess: txt('storyRecess'), canon: txt('storyCanon'),
      caption: el('beatCaption').textContent
    },
    playState: {treatment: ps.treatment, stepDown: ps.stepDown, recess: ps.recess,
      pair: ps.pair, fracture: ps.fracture, cascade: ps.cascade,
      acted: ps.acted, act: ps.act, canon: ps.canon, custody: ps.custody},
    anim: anim
  };
}"""

VERIFY_JS = r"""(ord) => {
  applyStep(ord, false);
  window.__graph.settle();
  if (typeof view !== 'undefined' && typeof viewT !== 'undefined') {
    view.x = viewT.x; view.y = viewT.y; view.k = viewT.k; }
  window.__graph.tick(2);
  const el = id => document.getElementById(id);
  const rosterEl = el('storyRoster');
  const roster = (rosterEl && !rosterEl.hidden)
    ? [...rosterEl.children].map(r => ({
        fidx: r.querySelector('.fidx') ? r.querySelector('.fidx').textContent : null,
        ftext: r.querySelector('.ftext') ? r.querySelector('.ftext').textContent : null }))
    : null;
  return { text: el('storyText').textContent,
           denom: el('storyDenom').hidden ? null : el('storyDenom').textContent,
           caption: el('beatCaption').textContent, roster: roster };
}"""


def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--wt", required=True, help="worktree of the form under capture")
    ap.add_argument("--out", required=True, help="capture set directory to create")
    args = ap.parse_args()

    head_full = subprocess.check_output(
        ["git", "-C", args.wt, "rev-parse", "HEAD"]).decode().strip()
    head_short = head_full[:7]
    graph_dir = os.path.join(args.wt, "graph")
    out = args.out
    os.makedirs(out, exist_ok=True)

    index = {
        "instrument": "the capture pass — the graph's standing witness (Session 8, pair 30, Act 2)",
        "head_full": head_full, "head_short": head_short,
        "page": "graph/index.html — the main graph page; the five depth stops are the cuts. "
                "Session pages carry their own progression machinery and are out of this set's scope.",
        "substrate": "rendered by the same code path and build as the live tour serves: the worktree's "
                     "own graph/index.html at the bound HEAD, served over local HTTP, driven in real "
                     "Chromium (Playwright). No substrate difference from the live tour's page.",
        "code_path": "__graph.playTo(0) enters the tour; per stop __graph.setDepth(stop); per step "
                     "applyStep(ord, false) — the beat slider's own stepping call — then the settled "
                     "state: __graph.settle(), camera snapped to its target, __graph.tick(2).",
        "evidentiary_class": "structure and legibility only — what stands on each step, whole, readable, "
                             "in order. Captures witness nothing about motion as experienced and "
                             "nothing about engagement. Animation is denominated on each record from "
                             "the tour's own data and standing state.",
        "viewport": {"width": 1440, "height": 900, "deviceScaleFactor": 1},
        "screenshot": {"format": "jpeg", "quality": 72,
                       "scale": "1 CSS px = 1 image px — full resolution, no downscale"},
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "stops": {}, "totals": {},
    }

    port = free_port()
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"],
                           cwd=graph_dir, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    page_errors = []
    try:
        time.sleep(1.0)
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            pg = browser.new_page(viewport={"width": 1440, "height": 900})
            pg.on("pageerror", lambda e: page_errors.append(str(e)))
            pg.goto(f"http://127.0.0.1:{port}/index.html")
            pg.wait_for_function(
                "typeof window.__graph !== 'undefined' && typeof computeSteps === 'function'",
                timeout=30000)
            pg.evaluate("window.__graph.playTo(0)")

            total_steps = 0
            for stop in range(5):
                pg.evaluate(f"window.__graph.setDepth({stop})")
                info = pg.evaluate("""() => ({ name: window.__graph.depthState().depthName,
                    presented: BEATS.map(e => e.id), tourSteps: computeSteps().length,
                    stats: window.__graph.tourStats() })""")
                stop_dir = os.path.join(out, f"stop{stop}")
                os.makedirs(stop_dir, exist_ok=True)
                records = []
                for ord_ in range(info["tourSteps"]):
                    rec = pg.evaluate(CAPTURE_JS, ord_)
                    # frames carry launched flows and arrival rings; give the
                    # transient its moment, then take the settled state.
                    pg.wait_for_timeout(350 if rec["kind"] == "frame" else 40)
                    fname = f"step-{ord_:04d}.jpg"
                    pg.screenshot(path=os.path.join(stop_dir, fname), type="jpeg", quality=72)
                    rec["file"] = f"stop{stop}/{fname}"
                    records.append(rec)
                covered = [b for r in records for b in r["beatIds"]]
                index["stops"][str(stop)] = {
                    "name": info["name"], "presented": info["presented"],
                    "tour_steps": info["tourSteps"], "tour_stats": info["stats"],
                    "records": records}
                total_steps += len(records)
                print(f"stop {stop} ({info['name']}): captured {len(records)} steps, "
                      f"tour's own count {info['tourSteps']}, presented {len(info['presented'])}", flush=True)
                with open(os.path.join(out, "index.json"), "w") as f:
                    json.dump(index, f, indent=1)

            # ---- reconciliation against the live tour (the correspondence gate,
            #      completeness direction): captured == the tour's own counts;
            #      beat coverage exactly once, in order, per stop.
            recon = {"pass": True, "stops": {}}
            for stop in range(5):
                st = index["stops"][str(stop)]
                covered = [b for r in st["records"] for b in r["beatIds"]]
                ok = (len(st["records"]) == st["tour_steps"]
                      and covered == st["presented"])
                recon["stops"][str(stop)] = {
                    "captured_steps": len(st["records"]), "tour_steps": st["tour_steps"],
                    "presented_beats": len(st["presented"]),
                    "covered_beats": len(covered), "coverage_exact_in_order": covered == st["presented"],
                    "pass": ok}
                recon["pass"] = recon["pass"] and ok
            index["reconciliation"] = recon
            print("RECONCILIATION:", json.dumps(recon), flush=True)

            # ---- correspondence re-verification, sampled, both directions:
            #      re-apply sampled live steps; their rendered texts must equal
            #      the captured records (no captured state without its live
            #      step). The reverse direction — no live step without its
            #      capture — is the reconciliation above, over every step.
            samples, mismatches = 0, []
            for stop in range(5):
                pg.evaluate(f"window.__graph.setDepth({stop})")
                st = index["stops"][str(stop)]
                ords = list(range(0, st["tour_steps"], 37))
                if st["tour_steps"] - 1 not in ords:
                    ords.append(st["tour_steps"] - 1)
                if stop == 3:  # every stretch frame + the step-232 neighbourhood
                    ords = sorted(set(ords) | {r["ord"] for r in st["records"]
                                               if r["kind"] == "frame"} |
                                  {230, 231, 232, 233, 234} & set(range(st["tour_steps"])))
                for o in ords:
                    live = pg.evaluate(VERIFY_JS, o)
                    cap = st["records"][o]
                    samples += 1
                    cap_denom = None if (not cap["card"]["denom"] or cap["card"]["denom"]["hidden"]) \
                        else cap["card"]["denom"]["text"]
                    for field, lv, cv in (("text", live["text"], cap["card"]["text"]["text"]),
                                          ("denom", live["denom"], cap_denom),
                                          ("caption", live["caption"], cap["card"]["caption"]),
                                          ("roster", live["roster"], cap["card"]["roster"])):
                        if lv != cv:
                            mismatches.append({"stop": stop, "ord": o, "field": field})
            index["correspondence_sample"] = {
                "sampled_steps": samples, "mismatches": mismatches,
                "pass": not mismatches,
                "note": "sampled live steps re-applied and read from the DOM after the capture; "
                        "rendered texts compared field for field against the captured records. "
                        "Every 37th step per stop, plus every frame step at the Web and the "
                        "step-232 neighbourhood."}
            print(f"CORRESPONDENCE SAMPLE: {samples} steps, {len(mismatches)} mismatches", flush=True)
            browser.close()
    finally:
        srv.terminate()

    index["totals"] = {"steps": total_steps,
                       "presented_beats_all_stops": sum(len(index["stops"][str(s)]["presented"]) for s in range(5)),
                       "page_errors": page_errors}
    index["complete"] = True
    with open(os.path.join(out, "index.json"), "w") as f:
        json.dump(index, f, indent=1)
    print(f"SET COMPLETE: {total_steps} steps bound to HEAD {head_full}")
    if page_errors:
        print("PAGE ERRORS:", page_errors[:5])
    if not index["reconciliation"]["pass"] or not index["correspondence_sample"]["pass"]:
        print("GATE FAILURE — see index.json"); sys.exit(1)


if __name__ == "__main__":
    main()
