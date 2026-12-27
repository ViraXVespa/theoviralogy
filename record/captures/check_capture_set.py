#!/usr/bin/env python3
"""THE STALE GUARD — the capture set's reader-side check (Session 8, pair 30).

Every read of a capture set goes through this check. A set is bound to the
HEAD it was taken on, named on its face (index.json: head_full). A reader
asking for the set of a different HEAD gets a REFUSAL naming the mismatch —
a set whose HEAD is not the form under review is refused, in the same terms
the watcher rule refuses a stale checkout: the witness does not silently
testify about a form it never saw.

Usage:
  check_capture_set.py <set-dir> <claimed-head>

<claimed-head> may be the full hash or an unambiguous abbreviation of at
least 7 characters. Exit codes: 0 = the set is the claimed HEAD's and its
integrity verifies; 2 = HEAD refusal; 1 = integrity failure.
"""
import json, os, sys


def main():
    if len(sys.argv) != 3:
        print(__doc__); return 1
    set_dir, claimed = sys.argv[1], sys.argv[2].strip().lower()
    idx_path = os.path.join(set_dir, "index.json")
    if not os.path.exists(idx_path):
        print(f"REFUSAL — no capture set at {set_dir} (index.json absent): "
              f"there is no set here to read for any HEAD.")
        return 2
    with open(idx_path) as f:
        index = json.load(f)
    head_full = index["head_full"].lower()

    if not (claimed == head_full or (len(claimed) >= 7 and head_full.startswith(claimed))):
        print(f"REFUSAL — stale set: this capture set is bound to HEAD {index['head_full']} "
              f"({index['head_short']}); the claimed HEAD '{sys.argv[2]}' does not match it. "
              f"A set whose HEAD is not the form under review is refused — re-take the capture "
              f"pass on the claimed form, or read the set of the form it names.")
        return 2
    print(f"HEAD OK — the set is bound to {index['head_full']}, the claimed HEAD.")

    failures = []
    total_records = 0
    for stop, st in sorted(index["stops"].items()):
        covered = []
        for rec in st["records"]:
            total_records += 1
            covered.extend(rec["beatIds"])
            if not os.path.exists(os.path.join(set_dir, rec["file"])):
                failures.append(f"stop {stop} step {rec['ord']}: capture file missing ({rec['file']})")
        if len(st["records"]) != st["tour_steps"]:
            failures.append(f"stop {stop}: {len(st['records'])} records against the tour's "
                            f"{st['tour_steps']} steps")
        if covered != st["presented"]:
            failures.append(f"stop {stop}: covered beats do not reproduce the presented set "
                            f"exactly once, in order ({len(covered)} covered, "
                            f"{len(st['presented'])} presented)")
    if not index.get("reconciliation", {}).get("pass"):
        failures.append("the set's own reconciliation does not pass")
    if not index.get("correspondence_sample", {}).get("pass"):
        failures.append("the set's correspondence sample does not pass")
    if failures:
        print("INTEGRITY FAILURE:")
        for f_ in failures:
            print(" -", f_)
        return 1
    print(f"INTEGRITY OK — {total_records} step records across {len(index['stops'])} stops; "
          f"every capture file present; beat coverage exact, in order, at every stop.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
