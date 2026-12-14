#!/usr/bin/env python3
"""Theoviralogy graph generator — Session 7 plan §5 step 2.

Custody rule (the Church of the Letter's specification, S1–S5): the seven
published graph pages are RENDERINGS. They are never hand-edited. The only
hand-edited sources are:

    graph/shell.html      the one shared shell, with three slot lines:
                          <!--SLOT:title-->, <!--SLOT:session--> and
                          <!--SLOT:ledger-->
    graph/data/*.js       the seven per-page data sources (title + session)
    graph/data/ledger.json  the derived ledger (Session 7 step 3): its beats
                          array is substituted verbatim at the ledger slot,
                          byte-identical in all seven pages

Usage:
    python3 graph/build.py           render all seven pages in place
    python3 graph/build.py --check   drift check: render in memory and diff
                                     against the published files on disk;
                                     exit 1 naming any file that drifts

The render is deterministic: same sources, same bytes. No clock, no
randomness, nothing injected — any stamp lives in the data sources, never
in this script (spec S3).

The drift check's scope is exactly the seven rendered paths. The frozen
exhibit under before/ is never read, rendered, or swept in.
"""

import json
import pathlib
import sys

GRAPH_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = GRAPH_DIR.parent
SHELL_PATH = GRAPH_DIR / "shell.html"
DATA_DIR = GRAPH_DIR / "data"

SLOT_TITLE = b"<!--SLOT:title-->\n"
SLOT_SESSION = b"<!--SLOT:session-->\n"
SLOT_LEDGER = b"<!--SLOT:ledger-->\n"


def ledger_line():
    """The ledger slot's substitution: the derived ledger's beats array,
    verbatim JSON, in one script line — identical for every page."""
    artefact = json.loads((DATA_DIR / "ledger.json").read_text(encoding="utf-8"))
    beats = json.dumps(artefact["beats"], ensure_ascii=False,
                       separators=(",", ":"))
    return ("<script>const LEDGER_BEATS = " + beats + ";</script>\n").encode("utf-8")


def load_pages():
    """Read the per-page data sources in canonical order (main, then 1..6)."""
    pages = []
    for f in sorted(DATA_DIR.glob("*.js")):
        text = f.read_text(encoding="utf-8")
        anchor = text.index("const PAGE_DATA =")
        start = text.index("{", anchor)
        depth = 0
        for i in range(start, len(text)):
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
                if depth == 0:
                    pages.append(json.loads(text[start:i + 1]))
                    break
        else:
            raise ValueError(f"{f}: unbalanced PAGE_DATA object")
    for p in pages:
        if set(p) != {"path", "title", "session"}:
            raise ValueError(f"data source for {p.get('path')}: keys must be "
                             "path/title/session")
    pages.sort(key=lambda p: 0 if p["session"] is None else p["session"])
    return pages


def render(shell_lines, page, ledger):
    out = []
    for line in shell_lines:
        if line == SLOT_LEDGER:
            out.append(ledger)
        elif line == SLOT_TITLE:
            out.append(("<title>" + page["title"] + "</title>\n").encode("utf-8"))
        elif line == SLOT_SESSION:
            if page["session"] is not None:
                out.append(("<script>window.__SESSION=%d</script>\n"
                            % page["session"]).encode("utf-8"))
            # session is None (the main page): the slot line emits nothing.
        else:
            out.append(line)
    return b"".join(out)


def shell_lines():
    data = SHELL_PATH.read_bytes()
    parts = data.split(b"\n")
    if parts[-1] != b"":
        raise ValueError("shell.html must end with a newline")
    lines = [p + b"\n" for p in parts[:-1]]
    if lines.count(SLOT_TITLE) != 1 or lines.count(SLOT_SESSION) != 1 \
            or lines.count(SLOT_LEDGER) != 1:
        raise ValueError("shell.html must contain exactly one title slot, "
                         "one session slot and one ledger slot")
    return lines


def first_diff(a: bytes, b: bytes):
    """(offset, line_a, line_b) of the first differing byte, or None."""
    n = min(len(a), len(b))
    for i in range(n):
        if a[i] != b[i]:
            off = i
            break
    else:
        if len(a) == len(b):
            return None
        off = n
    def line_at(data, off):
        start = data.rfind(b"\n", 0, off) + 1
        end = data.find(b"\n", off)
        if end == -1:
            end = len(data)
        line = data[start:end].decode("utf-8", errors="replace")
        col = off - start
        if len(line) > 200:  # show a window around the differing character
            lo = max(0, col - 80)
            hi = min(len(line), col + 120)
            line = ("..." if lo else "") + line[lo:hi] + ("..." if hi < len(line) else "")
        return line
    return off, line_at(a, off), line_at(b, off)


def main(argv):
    check = "--check" in argv
    lines = shell_lines()
    pages = load_pages()
    rendered = {p["path"]: render(lines, p, ledger_line()) for p in pages}

    if not check:
        for path, blob in rendered.items():
            dest = REPO_ROOT / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(blob)
            print(f"rendered {path} ({len(blob)} bytes)")
        return 0

    drift = 0
    for path, blob in rendered.items():
        dest = REPO_ROOT / path
        if not dest.exists():
            print(f"DRIFT {path}: published file missing on disk")
            drift += 1
            continue
        disk = dest.read_bytes()
        d = first_diff(blob, disk)
        if d is None:
            print(f"MATCH {path}")
        else:
            off, want, got = d
            print(f"DRIFT {path}: first difference at byte {off}")
            print(f"  rendered: {want}")
            print(f"  on disk:  {got}")
            drift += 1
    # A hand-added graph/session-*/index.html the data sources do not name
    # is drift too. (Scope is the rendered set only; before/ is excluded.)
    for extra in sorted((GRAPH_DIR).glob("session-*/index.html")):
        rel = extra.relative_to(REPO_ROOT).as_posix()
        if rel not in rendered:
            print(f"DRIFT {rel}: published file with no data source")
            drift += 1
    if drift:
        print(f"drift check FAILED: {drift} file(s) differ from the sources")
        return 1
    print("drift check passed: all published files match the sources")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
