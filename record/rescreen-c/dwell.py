import json
log = json.load(open("log.json"))
polls = log["polls"]
print("EVENTS:", json.dumps(log["events"], indent=1))
# dwell per beat: time between successive beat values first appearing
first_seen = {}
for p in polls:
    b = p["beat"]
    if b not in first_seen:
        first_seen[b] = p["t"]
beats = sorted(first_seen)
dwells = {}
for i, b in enumerate(beats):
    if i + 1 < len(beats):
        dwells[b] = round(first_seen[beats[i+1]] - first_seen[b], 2)
vals = sorted(dwells.values())
import statistics
print(f"beats seen: {len(beats)} (min {beats[0]}, max {beats[-1]})")
print(f"dwell n={len(vals)} mean={statistics.mean(vals):.2f} median={statistics.median(vals):.2f} max={vals[-1]} min={vals[0]}")
over = {b: d for b, d in dwells.items() if d > 7.7}
print(f"dwells > 7.7s: {len(over)} -> {over}")
under = {b: d for b, d in dwells.items() if d < 2.2}
print(f"dwells < 2.2s: {len(under)} -> {under}")
# early vs late pacing
early = [dwells[b] for b in beats[:40] if b in dwells]
late = [dwells[b] for b in beats[-40:] if b in dwells]
mid = [dwells[b] for b in beats[100:140] if b in dwells]
print(f"mean dwell beats 0-39: {statistics.mean(early):.2f} | 100-139: {statistics.mean(mid):.2f} | last 40: {statistics.mean(late):.2f}")
# narration: distinct story texts
stories = {}
for p in polls:
    stories.setdefault(p["storyHash"], p["storyText"])
print(f"distinct story texts: {len(stories)} across {len(polls)} state changes")
empty = [p for p in polls if not p["storyText"]]
print(f"states with EMPTY story text: {len(empty)}")
invis = [p for p in polls if not p["storyVisible"]]
print(f"states with story card hidden: {len(invis)}")
# final movement: last 30 beats' kickers/texts
print("\nFINAL MOVEMENT (beats >= 236):")
for p in polls:
    if p["beat"] >= 236:
        print(f"  b{p['beat']} t={p['t']} [{p['storyKicker']}] {p['storyText'][:90]!r} cap={p['caption'][:60]!r}")
