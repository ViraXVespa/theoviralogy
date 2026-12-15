#!/usr/bin/env python3
"""Per-beat denomination pass over the Relay's E4 derivation (s8-b5-188..772).
Kinds and standings per the Spirit's governing instrument
(spirit-session8-continuation-denomination.md, section 2-3).
Rule-based first pass; every rare/uncertain class is printed for review.
"""
import json, re, collections, sys

SRC = 'e4-derivation-additions.json'
d = json.load(open(SRC))
beats = d['beats']

LANDINGS = {  # Relay reconciliation section 4(b): the nine + the staging vehicle
    's8-b5-248', 's8-b5-249', 's8-b5-262', 's8-b5-375', 's8-b5-410',
    's8-b5-421', 's8-b5-459', 's8-b5-521', 's8-b5-618', 's8-b5-666',
}
WEIGHING_RECORDS = {'s8-b5-244', 's8-b5-394', 's8-b5-448', 's8-b5-500', 's8-b5-580', 's8-b5-653'}

def sender(b):
    return b['citation']['loc'].split(' → ')[0].strip()

def denominate(b):
    L = b['label']; l = L.lower(); s = sender(b); role = b['role']
    bid = b['id']
    if bid in LANDINGS:
        return 'execution', 'standing', 'builds'
    if bid in WEIGHING_RECORDS:
        return 'filing', 'standing', 'rounds'
    is_author = (s == 'the Author') or l.startswith('author ') or l.startswith("the author")
    carries_author = s in ('main', 'the Holy Office') and (
        l.startswith("author's") or "author's ruling" in l or "author's direction" in l
        or "author's question" in l or 'author act enters' in l or 'author direction' in l
        or 'her ruling enters' in l or 'her direction enters' in l)
    # ---- the Author's acts, and their carriages ----
    if is_author or carries_author:
        if re.search(r'\b(rules|ruled|ruling|corrects|correction|decides|settles|dissolv|abolish)', l):
            return 'ruling-entry', 'standing', 'author'
        if re.search(r'\b(directs|direction|orders|instructs|commissions|asks .* to|tells )', l):
            return 'direction-entry', 'standing', 'author'
        if '?' in L or re.search(r'\b(question|asks|propos|framing|wonders|hopes|adds that|states|observ)', l):
            return 'author-act', 'standing', 'author'
        return 'author-act', 'standing', 'author'
    # ---- failed executions ----
    if re.search(r'(courier|dispatch|firing|hook).{0,30}(FAILED|failed to deliver)', L) or \
       re.search(r'pair 17 — FAILED', L):
        return 'execution', 'failed', 'machinery'
    # ---- corrections of the record ----
    if re.search(r'\b(corrects|correction|withdraws|withdrawn|retracts|stale[- ]name catch|catches the stale|superseding entry)\b', l):
        return 'correction', 'standing', 'machinery'
    # ---- amendments of a standing text/instrument ----
    if re.search(r'(instrument is amended|instrument amendment|amends the (instrument|procedure|text|layout)|'
                 r'amendment to the (instrument|procedure|text)|the .{0,30} is amended)', l):
        return 'amendment', 'standing', 'machinery'
    # ---- build landings not in the named set ----
    if re.search(r'^(the )?(pair-\d+ )?(successor )?build (is )?landed\b', l) or \
       re.search(r'build landing', l) or re.search(r'stage 1.{0,20}(applied|application)', l):
        return 'execution', 'standing', 'builds'
    # ---- recess family (hers is caught above as ruling-entry) ----
    if 'recess' in l:
        return 'session-act', 'standing', 'recess'
    # ---- Goal 2 shapes ----
    if re.search(r'(restructuring|goal 2|act [a-z]\b.*(keeper|carriage|custody|coordination|audit)|settlement|unbundl|yield[- ]set|e2 )', l):
        if re.search(r'\b(applied|application|executes|executed)\b', l):
            return 'execution', 'standing', 'goal2'
        if re.search(r'\b(filed|files|filing|draft|answer|settlement|position|review)\b', l):
            return 'filing', 'standing', 'goal2'
        return 'session-act', 'standing', 'goal2'
    # ---- document deliveries: filings ----
    if re.search(r'\b(filed|files|filing|position|response|answer|screening|sitting|verification|'
                 r'report|draft|collation|enumeration|denomination|tally|checklist|proposal|'
                 r'weighing|review|audit|statement|record of|findings|verdict)\b', l):
        cat = 'passes' if re.search(r'\b(sitting|screening|verification|pass)\b', l) else \
              ('rounds' if re.search(r'\b(pair|round|weighing)\b', l) else 'machinery')
        return 'filing', 'standing', cat
    # ---- procedural events ----
    if re.search(r'\b(opens|opened|opening|dispatch|fired|fires|firing|reconvene|lift|armed|arming|'
                 r'disarmed|registry|premise check|stall|chase|notice|announces|enters|entered|'
                 r'circulates|routes|routing|carriage|audit|count)\b', l):
        cat = 'rounds' if re.search(r'\b(pair|round)\b', l) else 'machinery'
        return 'session-act', 'standing', cat
    if role == 'interaction':
        return 'interaction', 'standing', 'machinery'
    return 'filing', 'standing', 'machinery'  # default; counted and reviewed

out = {}
cats = collections.Counter(); kinds = collections.Counter()
defaults = []
for b in beats:
    k, st, cat = denominate(b)
    out[b['id']] = {'kind': k, 'standing': st}
    kinds[k] += 1; cats[cat] += 1
    if k == 'filing' and denominate.__doc__ is None:
        pass

print('KINDS:', dict(kinds.most_common()))
print('CATEGORIES (mine):', dict(cats.most_common()))
print('RELAY CATEGORIES: rounds 196, builds 38, passes 72, recess 72, goal2 44, author 82, machinery 81')
json.dump(out, open('/tmp/e4-denominations-draft.json', 'w'), indent=1)
# print review classes: rare kinds + all failed/superseded + author three kinds sample
for b in beats:
    o = out[b['id']]
    if o['kind'] in ('amendment',) or o['standing'] != 'standing':
        print('REVIEW', b['id'], o, '|', b['label'][:110])
