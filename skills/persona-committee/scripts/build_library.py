#!/usr/bin/env python3
"""Maintainer tool: copy the competitor Marketing Asset Library into the skill, scrubbed for publication.

    python3 scripts/build_library.py <source library folder>

Verbatim competitor excerpts (block quotes) are kept as published. Any other sentence that carries internal
Nebius guidance about specific accounts (terms listed under "library_deny" in the local private-rules file)
is dropped. Then run scripts/publish_check.py before committing.
"""
import re
import shutil
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL))
from committee.config import private_rules  # noqa: E402

OUT = SKILL / "data" / "competitors"
DENY = [re.compile(r"(?<![A-Za-z0-9])" + re.escape(t) + r"(?![A-Za-z0-9])") for t in private_rules().get("library_deny", [])]
SENT = re.compile(r"(?<=[.!?;\"”)])\s+(?=[A-Z\"“(*])")


def bad(text):
    return any(d.search(text) for d in DENY)


def scrub(line):
    if line.lstrip().startswith(">") or not bad(line):
        return line
    if line.lstrip().startswith("|"):
        return None
    m = re.match(r"^(\s*(?:[-*]|\d+\.)\s+|\s*)", line)
    kept = [s for s in SENT.split(line[m.end():]) if not bad(s)]
    return (m.group(1) + " ".join(kept)).rstrip() if kept else None


def build(src):
    src = Path(src).expanduser()
    if OUT.exists():
        shutil.rmtree(OUT)
    dropped = 0
    for f in src.rglob("*.md"):
        lines = []
        for line in f.read_text(encoding="utf-8").splitlines():
            new = scrub(line)
            if new is None or (new != line and not new.strip()):
                dropped += 1
                continue
            lines.append(new)
        # author-specific leftovers: local scratch paths, the maintainer's name
        lines = [re.sub(r"/private/tmp/\S+|/Users/[^/\s]+/\S+", "[local path]", ln) for ln in lines]
        lines = [ln.replace("Abhishek Ratna", "the maintainer").replace("Abhishek's approval", "the maintainer's approval").replace("Abhishek", "the maintainer") for ln in lines]
        dest = OUT / f.relative_to(src)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Copied {sum(1 for _ in OUT.rglob('*.md'))} files; dropped {dropped} lines of internal account guidance.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    build(sys.argv[1])
