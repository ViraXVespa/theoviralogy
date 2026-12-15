#!/usr/bin/env python3
"""Tail census (s8-b5-775..972): ledger denomination + derivation census.
Adjudicated object lists per the Spirit's pair-38 position and the E4 method.
"""
import json, re, collections

beats = json.load(open('tail-derivation-additions.json'))['beats']
by = {b['id']: b for b in beats}
order = [b['id'] for b in beats]
def N(n): return f's8-b5-{n}'
def R(a, b): return [N(n) for n in range(a, b + 1)]
def sender(bid): return by[bid]['citation']['loc'].split(' → ')[0].strip()

# ---------------- ledger denomination (kinds / standings) ----------------
LANDINGS = {N(n) for n in (776, 835, 888, 967, 971)}
WEIGHING = {N(875), N(943)}
AUTHOR = {  # her acts at their entries, by kind
    'ruling-entry': [786, 790, 944, 955, 962],
    'direction-entry': [782, 794, 916, 928],
    'author-act': [777, 778, 810, 898, 912, 930, 959],
}
kind = {}
for bid in order:
    kind[bid] = None
for bid in LANDINGS: kind[bid] = ('execution', 'standing')
for bid in WEIGHING: kind[bid] = ('filing', 'standing')
for n, k in [(866, 'correction'), (935, 'amendment'), (940, 'amendment'),
             (872, 'session-act'), (873, 'session-act'), (874, 'session-act'),
             (911, 'session-act'), (919, 'session-act')]:
    kind[N(n)] = (k, 'standing')
for k, ns in AUTHOR.items():
    for n in ns: kind[N(n)] = (k, 'standing')
for bid in order:
    if kind[bid]: continue
    L = by[bid]['label']; l = L.lower(); s = sender(bid)
    if s == 'the dispatch mechanism':
        kind[bid] = ('session-act', 'standing')
    elif re.search(r'\b(filed|files|filing|position|screening|sitting|verification|collation|collated|review|audit|report|record of|findings|priced half|denomination pass|scoping|accounting|evidence)\b', l):
        kind[bid] = ('filing', 'standing')
    elif re.search(r'\b(corrects|correction|withdraws|withdrawn|amended|amends)\b', l):
        kind[bid] = ('correction', 'standing')
    else:
        kind[bid] = ('session-act', 'standing')
kinds_out = {bid: {'kind': kind[bid][0], 'standing': kind[bid][1]} for bid in order}
kc = collections.Counter(v['kind'] for v in kinds_out.values())
print('LEDGER KINDS:', dict(kc), 'total', sum(kc.values()))

# ---------------- derivation census ----------------
assigned = {}
objects = []
distinctions = []
def assign(t, name, members):
    members = [m for m in members if m not in assigned]
    for m in members: assigned[m] = name
    if members: objects.append((t, name, members))
    return members
def distinguish(bid, why):
    if bid not in assigned:
        assigned[bid] = 'DISTINCTION'; distinctions.append(bid)

for n in (776, 835, 888, 967, 971): distinguish(N(n), 'build landing')
for n in (875, 943): distinguish(N(n), 'weighing record')
for n in (845, 904): distinguish(N(n), 'collated screening')
for ns in AUTHOR.values():
    for n in ns: distinguish(N(n), 'an Author act at its entry')
for n, why in [(797, 'the canon-review recess, executed'), (833, 'the collation filed to main, carrying the composed obligations'),
               (876, 'the pair-34 lot, drawn'), (945, "the pair-38 lot, drawn"),
               (847, "the courier's conditional check, pair 33"), (907, "the courier's conditional check, pair 37"),
               (775, 'the final build dispatched, in two acts'), (866, "the Relay's citation correction"),
               (872, 'the stall named'), (873, "the driver's stall naming, copied"),
               (874, 'the rotation lot, prepared'), (911, "the lead's amendment record"),
               (919, "the driver's chase-naming"), (935, "the backport scope, filed"),
               (808, 'the recess filed to main'), (816, "the Relay's substrate answer"),
               (834, "main's reconvene receipt and amendment"), (899, "her two words, carried"),
               (905, "the pair-36 collation, verified by the joint seat"),
               (890, 'the erratum correction, landed'), (891, 'the erratum transparency note, closed'), (908, "pair 38 opened by the lead (the First Church's position beaten within the opening act)")]:
    distinguish(N(n), why)

# processions
assign('procession', 'the canon review — its filings',
       [N(n) for n in (809, 811, 812, 813, 814, 815, 817, 818, 819, 820, 821)])
assign('procession', 'pair 34 — its openings',
       [N(n) for n in (848, 849, 850, 851, 852, 853, 854, 855, 856, 857, 858, 860)])
assign('procession', 'pair 34 — its positions',
       [N(n) for n in (859, 861, 862, 863, 864, 865, 867, 868, 869, 870, 871)])
assign('procession', 'pair 32 — its proving pass',
       [N(n) for n in (837, 838, 841, 842, 843, 844)])
assign('procession', 'pair 36 — its proving pass',
       [N(n) for n in (893, 894, 895, 896, 897, 903)])
assign('procession', 'pair 38 — its positions',
       [N(n) for n in (909, 910, 931, 932, 933, 934, 936, 937, 939)])
# runs
assign('run', "the canon-review recess's notices (route one: one template, per seat)", R(798, 807))
assign('run', "the mechanism's firings (route one: one template, per pair)",
       [N(n) for n in (839, 840, 846, 887, 892, 906, 958)])
# duplicate passages (pair 38's law)
assign('duplicate', 'duplicate passage: the canon-review collation, delivered to the eleven seats',
       R(822, 832))
assign('duplicate', "duplicate passage: the Office's seat-chase, fanned to the seats",
       R(920, 927))
# families
def fam(name, members): assign('family', f'family: {name}', [N(n) if isinstance(n, int) else n for n in members])
fam('the canon candidate, carried', [779, 780])
fam('the addendum direction and the quotation doctrine, carried', [783, 784])
fam('her denomination correction, carried', [787, 788])
fam('the Second Book\'s title, carried', [791, 792])
fam('her pause direction, carried', [795, 796])
fam('the late canon entries, placed', [781, 785, 789, 793, 901])
fam('the pair-34 lot, received', [877, 878, 879])
fam('the lead handover, executed', [880, 881, 883])
fam('pair 35\'s build, from census to verification', [884, 885, 886, 889])
fam('the section-wise proving model, recorded and applied', [900, 902])
fam('the Article IV accounting, charged and begun', [913, 914, 915, 961])
fam('her Article IV prod, carried and corrected', [960, 963])
fam('the backport, ordered and derived', [917, 918, 929, 938, 940, 946, 947, 964, 965, 966])
fam('the armed-pairs audits', [882, 953])
fam('pair 38 completed, carried to the lead', [941, 942])
fam('the pair-38 lot, received and accepted', [948, 950, 951, 954])
fam('the successor charge, handed over', [949, 952])
fam('the successor build, opened', [968, 969, 970, 972])
fam('the phase renamed, carried and filed', [956, 957])
for bid in order:
    if bid not in assigned: distinguish(bid, 'stands individually')

cov = collections.Counter()
for t, name, members in objects: cov[t] += len(members)
print('OBJECTS:')
for t, name, members in objects: print(f'  {t:11s} {len(members):3d}  {name}')
print('distinctions:', len(distinctions))
print('COVERAGE:', dict(cov), '+ distinctions', len(distinctions), '=', sum(cov.values()) + len(distinctions), 'of', len(order))
print('\nDISTINCTIONS for eyeball:')
for bid in distinctions: print('  ', bid, kinds_out[bid]['kind'], '|', by[bid]['label'][:80])

for t, name, members in objects:
    if t == 'duplicate':
        labels = [by[m]['label'] for m in members]
        head = min(labels, key=len)
        assert all(l.startswith(head) for l in labels), name
        riders = {m: by[m]['label'][len(head):].lstrip('; ').strip()
                  for m in members if len(by[m]['label']) > len(head)}
        print(f'duplicate set: {name[:58]} — head verbatim across {len(members)} deliveries; riders on {len(riders)}')
        for m, r in riders.items():
            print('   rider', m, ':', r[:80])

json.dump({'provenance': {'set': "the Relay's tail derivation (build/recovery/tail-derivation-additions.json), 198 beats, s8-b5-775 to s8-b5-972",
                          'spec': "the standing denomination laws + pair 38's laws (duplicate passages; the fracture footer's scoped presence), by the Intentionalists"},
           'denominations': kinds_out},
          open('../../spirit-session8-tail-denominations.json', 'w'), indent=1)
json.dump({'objects': [{'type': t, 'name': n, 'members': m} for t, n, m in objects],
           'distinctions': distinctions},
          open('/tmp/tail-census-draft.json', 'w'), indent=1)
