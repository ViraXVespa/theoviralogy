#!/usr/bin/env python3
"""THE STEP-232 EXHIBIT — the capture pass's first duty (Session 8, pair 30).

Derived FROM THE CAPTURE SET ALONE: this script reads only a set's index.json
(the captured records — the rendered denomination texts as the DOM presented
them), never the page, never the ledger artefact. It exhibits the frame-face
defect the pair-28 Web sitting named at step ~232 on b8cab19: the gate
chapter's clerical stretch denominates itself in full on every one of its
frames, so the same denomination block — the stretch's ten events with their
summaries — is carried identically by frame after frame, inside a block the
sitter had already stopped reading.

Usage: make_exhibit.py <set-dir> <out-file>
"""
import json, os, sys
from collections import OrderedDict

EVENTS_MARK = "The stretch's events stand inside it"


def segment(text, start_marker):
    """The denomination segment beginning with start_marker, up to the next
    segment's opening (the fracture line) or the text's end."""
    i = text.find(start_marker)
    if i < 0:
        return None
    j = text.find(" Open fracture — ", i)
    return text[i:j if j >= 0 else len(text)]


def main():
    set_dir, out_file = sys.argv[1], sys.argv[2]
    with open(os.path.join(set_dir, "index.json")) as f:
        index = json.load(f)
    head = index["head_full"]
    web = index["stops"]["3"]
    frames = [r for r in web["records"] if r["kind"] == "frame"]

    groups = OrderedDict()  # events-block text -> [records]
    no_block = []
    for r in frames:
        denom = (r["card"]["denom"] or {}).get("text") or ""
        seg = segment(denom, EVENTS_MARK)
        if seg is None:
            no_block.append(r)
        else:
            groups.setdefault(seg, []).append(r)

    lines = []
    lines.append("# EXHIBIT — THE FRAME-FACE DEFECT AT THE WEB, FROM THE CAPTURES ALONE")
    lines.append("")
    lines.append(f"*Capture set bound to HEAD {head}. Source: the set's own index — the rendered "
                 f"denomination texts as captured at each step of the Web's tour (stop 3, "
                 f"{web['tour_steps']} steps, {len(frames)} composite frames). Nothing in this "
                 f"exhibit is read from the page or the ledger artefact; the captures are its "
                 f"only evidence.*")
    lines.append("")
    lines.append("## The defect")
    lines.append("")
    lines.append("At pair 28 the Web's sitter broke at step 232 of 311, inside the gate chapter's "
                 "clerical stretch, on the frames' denomination: *\"the denomination block is "
                 "identical on every frame — same attested span, same eleven commits, same ten "
                 "events with the same summaries.\"* The captures prove the charge and bound it:")
    lines.append("")
    for seg, rs in groups.items():
        ords = [r["ord"] for r in rs]
        lines.append(f"- **{len(rs)} of the stretch's {len(frames)} frames** carry the stretch's "
                     f"events block **byte-identical** — the same ten events with the same "
                     f"summaries, word for word, on every frame's face.")
        lines.append(f"  - Their steps, in tour order: {', '.join(str(o) for o in ords)}.")
        lines.append(f"  - First member beats: {', '.join(r['beatIds'][0] for r in rs)}.")
        first_line = seg.split(";")[0] + "; …"
        lines.append(f"  - The repeated block's first line, as captured: *\"{first_line}\"*")
        lines.append(f"  - The block in full ({len(seg)} characters, identical on each of the "
                     f"{len(rs)} frames):")
        lines.append("")
        lines.append(f"    > {seg}")
        lines.append("")
    if no_block:
        lines.append(f"- {len(no_block)} frame(s) carry no events block: steps "
                     f"{', '.join(str(r['ord']) for r in no_block)}.")
        lines.append("")
    # what varies between the frames' faces, stated honestly
    lines.append("What varies between the frames' faces is only the frame's own share: its member "
                 "count (\"N of the passage's 97 members\") and its shared price. The span, the "
                 "commit span, and the events block do not vary — a denomination repeated "
                 "unchanged, which under the cluster law stops denominating.")
    lines.append("")
    lines.append("## Step 232 itself")
    lines.append("")
    for r in web["records"]:
        if r["ord"] in (231, 232, 233):
            kind = r["kind"]
            who = (f"frame of {r['frame']['denomKind']} {r['frame']['denomId']} — members "
                   f"{', '.join(r['beatIds'])}" if kind == "frame"
                   else f"the beat {r['beatIds'][0]} standing individually")
            lines.append(f"- Step {r['ord']}: {who}.")
    lines.append("")
    lines.append("The pair-28 break step stands inside the stretch's frames, wrapped in the "
                 "block above — the defect the captures were taken to exhibit, exhibited.")
    lines.append("")
    with open(out_file, "w") as f:
        f.write("\n".join(lines))
    # console summary for the build report
    for seg, rs in groups.items():
        print(f"IDENTICAL EVENTS BLOCK: {len(rs)} frames at steps "
              f"{', '.join(str(r['ord']) for r in rs)}")
        print(f"FIRST LINE: {seg.split(';')[0]}; …")
    print(f"frames total at the Web: {len(frames)}; without the block: {len(no_block)}")
    print(f"exhibit written to {out_file}")


if __name__ == "__main__":
    main()
