"""Check that every rule file in rules/ has a complete header and a unique id (run by CI)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ("id", "title", "version", "status", "area", "severity", "enforced_by")
SEVERITIES = {"fix", "consider", "note"}
ID_RE = re.compile(r"^[A-Z]{2}-\d{2}$")


# ── Header parsing ────────────────────────────────────────────────────────────
def header(path):
    """The key: value pairs between the opening '---' lines of a rule file."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None
    block = text.split("---\n", 2)[1]
    return dict(line.split(": ", 1) for line in block.strip().splitlines() if ": " in line)


# ── Checks ────────────────────────────────────────────────────────────────────
def main():
    problems, seen = [], {}
    for path in sorted((ROOT / "rules").glob("*/*.md")):
        h = header(path)
        if h is None:
            problems.append(f"{path}: no header"); continue
        missing = [k for k in REQUIRED if k not in h]
        if missing:
            problems.append(f"{path}: missing {missing}")
        if not ID_RE.match(h.get("id", "")):
            problems.append(f"{path}: bad id {h.get('id')!r}")
        if h.get("severity") not in SEVERITIES:
            problems.append(f"{path}: bad severity {h.get('severity')!r}")
        if not path.name.startswith(h.get("id", "?") + "-"):
            problems.append(f"{path}: file name does not start with its id")
        if h.get("id") in seen:
            problems.append(f"{path}: duplicate id, also {seen[h['id']]}")
        seen[h.get("id")] = path
    for p in problems:
        print(p)
    print(f"{len(seen)} rules checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
