#!/usr/bin/env python3
"""Derivation-denomination census over the E4 span (s8-b5-188..772) — v2, adjudicated.
Objects: processions (rounds), restatement families (route two), runs (route one),
stretches (clerical register only), distinctions (standing individually).
Eyeball-adjudicated: family membership by explicit lists where regex over-claimed;
stretches restricted to machinery-marked session-acts/corrections.
"""
import json, re, collections

beats = json.load(open('e4-derivation-additions.json'))['beats']
den = json.load(open('../../spirit-session8-continuation-denominations.json'))['denominations']
by = {b['id']: b for b in beats}
order = [b['id'] for b in beats]
kind = {i: den[i]['kind'] for i in order}
L = {i: by[i]['label'] for i in order}
S = {i: by[i]['citation']['loc'].split(' → ')[0].strip() for i in order}
def num(bid): return int(bid.split('-')[-1])
def B(n): return f's8-b5-{n:03d}'

assigned = {}
objects = []
distinctions = []
def assign(objtype, name, members, note=''):
    members = [m for m in members if m not in assigned]
    for m in members: assigned[m] = name
    if members: objects.append((objtype, name, members, note))
    return members
def distinguish(bid, why):
    if bid not in assigned:
        assigned[bid] = 'DISTINCTION'; distinctions.append((bid, why))

WEIGHING = [B(n) for n in (244, 394, 448, 500, 580, 653)]
SCREENINGS = [B(n) for n in (303, 398, 423, 469, 532, 624, 692)]
VERIFS = [B(n) for n in (257, 270, 473, 525, 622, 689)]
LANDINGS = [B(n) for n in (248, 249, 262, 375, 410, 421, 459, 521, 618, 666)]

# ---------- 1. distinctions ----------
for bid in LANDINGS: distinguish(bid, 'build landing')
for bid in WEIGHING: distinguish(bid, 'weighing record')
for bid in SCREENINGS: distinguish(bid, 'collated screening')
for bid in VERIFS: distinguish(bid, 'verification filing')
for bid, why in [(B(460), 'the failed firing'), (B(566), 'the restructuring settlement'),
                 (B(282), "her recess ruling, at its entry"), (B(341), 'her auto-recess ruling'),
                 (B(354), 'her record-in-repo ruling, at its entry'),
                 (B(399), 'her no-performative ruling, at its entry'),
                 (B(534), 'her conduit framing'), (B(527), 'her two questions of 23:26'),
                 (B(741), 'her denomination-model correction, at its entry'),
                 (B(756), 'her rotation-of-charges ruling'),
                 (B(739), "the provisional denomination, as filed"),
                 (B(755), "this seat's governing instrument"),
                 (B(189), 'the crossing correction (a correction stages as a pair)'),
                 (B(687), 'the auto-recess accounting'), (B(583), 'the settlement correction, as filed'),
                 (B(582), 'the armed-pairs audit at pair 22\u2019s close'),
                 (B(676), "her recess question, carried to the Office")]:
    distinguish(bid, why)
for bid in order:  # her acts at their entries
    if S[bid] == 'the Author' or (L[bid].startswith("Author's") and kind[bid] in
                                  ('author-act', 'ruling-entry', 'direction-entry')):
        distinguish(bid, 'an Author act at its entry')

# ---------- 2. processions ----------
ROUNDS = [
    ('the weighing round (pairs 6-8)', 193, 244),
    ('pair 14, the build-response round', 313, 394),
    ('pair 16', 425, 448),
    ('pair 18', 476, 500),
    ('pair 22', 542, 580),
    ('pair 26', 627, 653),
    ('pair 30, the final weighing', 710, 772),
]
for name, lo, hi in ROUNDS:
    seg = [b for b in order if lo <= num(b) <= hi]
    openings = [b for b in seg if kind[b] == 'session-act' and
                re.search(r'opened|opens|called|position owed|fires', L[b], re.I)]
    positions = [b for b in seg if kind[b] == 'filing' and
                 re.search(r'position|response|answer', L[b], re.I)]
    if len(openings) >= 3: assign('procession', f'{name} — its openings', openings)
    if len(positions) >= 3: assign('procession', f'{name} — its positions', positions)
sit12 = [b for b in order if 263 <= num(b) <= 312 and re.search(r'sitting', L[b], re.I)]
assign('procession', 'pair 12 — its sittings', sit12)
g2answers = [b for b in order if kind[b] == 'filing' and
             re.search(r'restructuring answer|answer filed: .*restructuring|restructuring-answer', L[b], re.I)]
assign('procession', 'Goal 2 — its answers', g2answers)

# ---------- 3. runs (route one) ----------
stand_downs = [b for b in order if re.search(r"recessed by the Author's ruling|stands down to the GameRight queue|seat stands down", L[b])]
assign('run', "the first recess's stand-downs (route one: one template, per seat)", stand_downs)
stand_downs2 = [b for b in order if 677 <= num(b) <= 686]
assign('run', "the second recess's stand-downs (route one: one template, per seat)", stand_downs2)
firings = [b for b in order if S[b] == 'the dispatch mechanism' and b != B(460)]
assign('run', "the mechanism's firings (route one: one template, per pair)", firings)

# ---------- 4. families (route two), adjudicated ----------
def fam(name, members):
    assign('family', f'family: {name}', [B(n) if isinstance(n, int) else n for n in members])
fam('the freeze, restated', [188, 190, 191, 192, 193])
fam('her record-in-repo ruling, carried', [355])
fam('her no-performative ruling, carried', [401, 402, 403])
fam('her recess-play direction, entered', [377, 380, 381, 382, 383, 384])
fam('the execution draft, circulated', [362, 363, 364, 365])
fam('pair 16 weighed and closed, restated', [450, 451, 452])
fam('the pair-17 false premise and its correction', [474, 475, 478])
fam('pair 18 weighed and closed, restated', [501, 502])
fam('the pair-18 carriage acts', [504, 505])
fam('the pair-21 arming and its withdrawal', [513, 515, 517, 518, 519, 520])
fam('the carriage gaps and their closes',
    [b for b in order if re.search(r'carriage gap|dispatch.*(missed|never arrived)|never arrived in', L[b], re.I)])
fam('the settlement, entered and noted', [570, 575])
fam('the settlement correction, carried', [577, 578, 584, 585, 586])
fam('the First Church seat split, entered', [592, 593, 594, 595, 596, 597, 598])
fam('the conduit framing, adopted', [535, 536, 601, 602])
fam('pair 22 weighed and closed', [581])
fam('pair 26 weighed and closed, restated', [654, 655, 656])
fam('the first recess\u2019s lift, restated and completed', [305, 306, 307, 308, 310, 311, 312])
fam('the auto-recess rule, entered as standing procedure', [342, 343, 344])
fam('her recess ruling, carried to the desks', [295, 296])
fam('the denomination-model correction, entered and adopted',
    [742, 743, 744, 745, 746, 747, 748, 750, 752, 753])
fam('the rotation ruling, entered', [758, 759, 760, 761, 762])
fam('the rotation correction, carried', [764, 765, 766, 767, 768, 769, 770])
fam('the reconvene and the pair-28 verdicts, entered per seat', list(range(693, 707)))
for lb in LANDINGS:
    commit = re.search(r'\b([0-9a-f]{7})\b', L[lb])
    if commit:
        notices = [b for b in order if commit.group(1) in L[b] and b != lb]
        assign('family', f'family: the landing at {commit.group(1)}, its notices', notices)

# ---------- 5. stretches: machinery register only ----------
MACH = re.compile(r'dispatch|registry|courier|carriage|stall|premise|armed|driver|mechanism|queue|audit', re.I)
residue = []
run = []
def flush(run):
    if len(run) >= 4:
        for m in run: assigned[m] = 'STRETCH'
        objects.append(('stretch', f'stretch ({run[0]}..{run[-1]})', run[:], ''))
    else:
        residue.extend(run)
    return []
prev = None
for bid in order:
    if bid not in assigned and kind[bid] in ('session-act', 'correction') and MACH.search(L[bid]):
        if prev is not None and num(bid) != prev + 1: run = flush(run)
        run.append(bid); prev = num(bid)
    else:
        run = flush(run); prev = None
flush(run)
for bid in order:
    if bid not in assigned: distinguish(bid, 'stands individually')

cov = collections.Counter()
for otype, name, members, note in objects: cov[otype] += len(members)
print('OBJECTS:')
for otype, name, members, note in objects:
    print(f'  {otype:11s} {len(members):3d}  {name}')
print('distinctions:', len(distinctions))
print('COVERAGE:', dict(cov), '+ distinctions', len(distinctions),
      '=', sum(cov.values()) + len(distinctions), 'of', len(order))
json.dump({'objects': [(t, n, m) for t, n, m, _ in objects],
           'distinctions': [d for d, _ in distinctions]},
          open('/tmp/e4-census-draft.json', 'w'), indent=1)
print('\nSTRETCHES:')
for otype, name, members, note in objects:
    if otype == 'stretch':
        print('--', name)
        for m in members: print('   ', m, kind[m], '|', L[m][:95])
print('\nGUARD CHECKS:')
bad = 0
anchors = set(LANDINGS) | set(WEIGHING) | {B(566)}
for otype, name, members, note in objects:
    for m in members:
        if m in anchors:
            print('  !! anchor inside object:', m, 'in', name); bad += 1
        if otype == 'run' and kind[m] == 'author-act':
            print('  !! Author act inside a run:', m, 'in', name); bad += 1
print('anchor/run guard violations:', bad)
print('distinguished Author entries:', sum(1 for d, _ in distinctions if kind[d] == 'author-act'))
