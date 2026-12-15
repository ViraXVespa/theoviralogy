#!/usr/bin/env python3
"""THE CLOSING CENSUS — the closing span denominated (s8-b5-973 →
s8-b5-1155), in the E4/tail census form (census_e4.py, census_tail.py).

The span's two halves denominate on two bases, both printed on the
artefact's face (closing_note):

  * the closing extension (973 → 1040) stands denominated per-beat
    by the Intentionalists as filed — spirit-session8-closing-
    extension-denomination-pass.md, kinds and standings at
    spirit-session8-closing-extension-denominations.json (68 of 68,
    all standing). This census's objects over the extension are
    adjudicated from that pass's own shape account (the processing
    round's openings and filings, the grievance openings) and the
    beats' faces.
  * the final segment (1041 → 1155) denominates by the standing
    routes in this build: the Intentionalists' denomination of the
    final segment, armed in the same landing as the Relay's
    derivation, had NOT landed when this census was taken (the
    staging tree checked 2026-12-15 — no spirit-session8-final-
    segment file stands). The objects below are adjudicated from
    the Relay's final-segment derivation
    (relay-session8-final-segment-derivation.md, its §3 movements)
    and the beats' own faces, under the standing laws (the round
    form for a round's company; one act's deliveries a passage;
    landings, rulings, openings and single acts at full weight as
    distinctions). If the Intentionalists' denomination lands, it
    reconciles against this census as the extension's reconciled
    against the Relay's.

The standing routes denominate no beat of this span (verified on
the appended ledger before this census was composed: 0 of 183),
so the census's objects are the span's whole denomination, and
the reconciliation below — every beat a member, a passage
delivery, or a distinction, exactly once — is the span's complete
account.

Run: python3 census_closing.py
Writes graph/data/closing-census.json in the worktree.
"""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
WT = HERE.parents[2] / "theoviralogy-build-wt"
SRC = WT / "graph/data/ledger-source.json"
OUT = WT / "graph/data/closing-census.json"


def bid(n):
    return f"s8-b5-{n}"


def rng(a, b):
    return [bid(n) for n in range(a, b + 1)]


OBJECTS = [
    # --- the closing extension's rounds -------------------------------
    {"type": "procession",
     "name": "the new Canon's processing — its filings",
     "members": [bid(n) for n in
                 (1009, 1010, 1011, 1013, 1014, 1015, 1016, 1017,
                  1021, 1022, 1023)]},
    {"type": "duplicate",
     "name": "duplicate passage: the new Canon's processing, opened "
             "on the seats in turn",
     "telling": bid(1001),
     "roster": [bid(n) for n in (1002, 1003, 1004, 1005, 1006, 1007,
                                 1019)],
     "head": "The new Canon's processing is opened — the eight "
             "entries reviewed, reconciled, and studied against "
             "the whole corpus; the filing owed by each seat in "
             "its own denomination",
     "riders": {}},
    {"type": "duplicate",
     "name": "duplicate passage: the grievance rounds, opened on "
             "the seats and the Street",
     "telling": bid(1031),
     "roster": [bid(n) for n in (1032, 1033, 1034, 1035, 1036, 1037,
                                 1038, 1039, 1051)],
     "head": "The grievance rounds are OPEN (step 13) — contestable "
             "on the round's face: the Office's C5 votes-cast base "
             "ruling, the audit-keeper settlement, and every act "
             "of the closing as it stands",
     "riders": {}},
    # --- the final segment's rounds -----------------------------------
    {"type": "procession",
     "name": "the grievance round — its statements",
     "members": rng(1041, 1049) + [bid(1052)]},
    {"type": "procession",
     "name": "the deliberation on the Street's six — its cases",
     "members": [bid(n) for n in
                 (1056, 1057, 1058, 1060, 1061, 1062, 1063, 1066,
                  1067, 1071, 1072, 1099)]},
    {"type": "procession",
     "name": "the Article IV witnessing — its filings and answers",
     "members": [bid(n) for n in
                 (1059, 1068, 1069, 1070, 1073, 1075, 1076, 1079,
                  1080, 1083, 1090, 1093, 1095, 1101, 1103)]},
    {"type": "procession",
     "name": "the Stage 6 witnessing — its filings",
     "members": [bid(n) for n in
                 (1082, 1085, 1086, 1087, 1088, 1089, 1091, 1092,
                  1094, 1097, 1098, 1109)]},
    {"type": "procession",
     "name": "the grievance vote — its ballots",
     "members": rng(1104, 1108) + rng(1110, 1114) + [bid(1124)]},
    {"type": "procession",
     "name": "the closing loop — its ballots",
     "members": rng(1132, 1142)},
    {"type": "procession",
     "name": "the departures",
     "members": rng(1145, 1154)},
]

DISTINCTIONS = [bid(n) for n in (
    # the closing extension: the census filings and the backport
    # landings, the Author's acts and main's, the build's landing,
    # the proving pairs' acts, the openings that are their own acts,
    # the sweep, the certification of the capture set, the witness
    # set, the collation, the stalls and pokes, the accounting, the
    # derivation's own call
    973, 974, 975, 976, 977, 978, 979, 980, 981, 982, 983, 984,
    985, 986, 987, 988, 989, 990, 991, 992, 993, 994, 995, 996,
    997, 998, 999, 1000, 1008, 1012, 1018, 1020, 1024, 1025, 1026,
    1027, 1028, 1029, 1030, 1040,
    # the final segment: the Street's six (the round's object), the
    # rounds' openings, the Author's ruling, the landings, the
    # Office's cure and record acts, the collation, the builder's
    # six answers (one seat's series, each carrying its own cure),
    # the denomination, the lot, the count, the media, the
    # certification, the loop's passage, the cure verified, the
    # arming call
    1050, 1053, 1054, 1055, 1064, 1065, 1074, 1077, 1078, 1081,
    1084, 1096, 1100, 1102, 1115, 1116, 1117, 1118, 1119, 1120,
    1121, 1122, 1123, 1125, 1126, 1127, 1128, 1129, 1130, 1131,
    1143, 1144, 1155,
)]

PROVENANCE = {
    "spec": "the standing denomination laws + pair 38's laws, "
            "applied over the closing span by this build's census: "
            "the closing extension (s8-b5-973 → s8-b5-1040) "
            "denominated per-beat by the Intentionalists as filed "
            "(spirit-session8-closing-extension-denomination-pass.md; "
            "kinds and standings at spirit-session8-closing-extension-"
            "denominations.json, 68 of 68, all standing), its objects "
            "adjudicated from that pass's shape account; the final "
            "segment (s8-b5-1041 → s8-b5-1155) denominated by the "
            "standing routes in this build — the Intentionalists' "
            "denomination of the final segment had not landed when "
            "the census was taken (the staging tree checked "
            "2026-12-15: no spirit-session8-final-segment file "
            "stands), its objects adjudicated from the Relay's "
            "final-segment derivation (relay-session8-final-segment-"
            "derivation.md §3) and the beats' own faces",
    "set": "the Relay's closing extension derivation "
           "(build/recovery/closing-extension-additions.json, 68 "
           "beats, s8-b5-973 → s8-b5-1040) + the Relay's final "
           "segment derivation (build/recovery/final-segment-"
           "additions.json, 115 beats, s8-b5-1041 → s8-b5-1155); "
           "the ledger whole stands at 1,849",
    "named_items": "the grievance rounds' opening act is beaten in "
                   "two spans — nine deliveries in the closing "
                   "extension, the tenth (the Intentionalists' "
                   "copy, s8-b5-1051) in the final segment — and "
                   "denominates as one passage across the seam; "
                   "pair 36's priced half, carried forward on the "
                   "tail census's face, stands discharged in this "
                   "span at s8-b5-985; the grievance outcome's own "
                   "filing (office-session8-grievance-outcome.md) "
                   "carries no beat — no transcript attestation "
                   "stands for the Office's collation message "
                   "(the Relay's final-segment derivation §5) — a "
                   "named gap, carried on the artefact's face",
}


def main():
    src = json.loads(SRC.read_text(encoding="utf-8"))
    span = [b["id"] for b in src["beats"]
            if b["id"].startswith("s8-b5-")
            and int(b["id"].split("-b5-")[1]) >= 973]
    claimed = {}
    for obj in OBJECTS:
        members = ([obj["telling"]] + list(obj["roster"])
                   if obj["type"] == "duplicate"
                   else list(obj["members"]))
        for m in members:
            assert m not in claimed, f"{m} claimed twice"
            claimed[m] = obj["name"]
    for d in DISTINCTIONS:
        assert d not in claimed, f"{d} claimed twice"
        claimed[d] = "distinction"
    missing = [b for b in span if b not in claimed]
    extra = [b for b in claimed if b not in set(span)]
    assert not missing, f"unaccounted: {missing}"
    assert not extra, f"claimed outside the span: {extra}"
    census = {"provenance": PROVENANCE, "objects": OBJECTS,
              "distinctions": DISTINCTIONS,
              "fracture_stretches": {
                  "fracture": "none in this span",
                  "note": "no beat of the closing span cites a "
                          "fracture's key (the glosses schism, "
                          "§6.1); the fractures census is unchanged "
                          "by this span and no stretch stands in it"}}
    OUT.write_text(json.dumps(census, indent=1, ensure_ascii=False),
                   encoding="utf-8")
    proc = sum(len(o["members"]) for o in OBJECTS
               if o["type"] == "procession")
    pas = sum(1 + len(o["roster"]) for o in OBJECTS
              if o["type"] == "duplicate")
    print(f"closing census: {len(span)} span beats — "
          f"{sum(1 for o in OBJECTS if o['type'] == 'procession')} "
          f"processions ({proc} members), "
          f"{sum(1 for o in OBJECTS if o['type'] == 'duplicate')} "
          f"passages ({pas} deliveries), "
          f"{len(DISTINCTIONS)} distinctions; every beat accounted "
          f"exactly once")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
