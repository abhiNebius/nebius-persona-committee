#!/usr/bin/env python3
"""Publication check: run before every commit or marketplace upload.

    python3 scripts/publish_check.py            # working tree only
    python3 scripts/publish_check.py --history  # working tree and every commit on the branch being published

Fails (exit 1) on anything that must not ship:
  - secrets: API keys, tokens, private keys;
  - internal citations and sources: "[internal: ...]", Slack or Granola record names;
  - documents marked internal-only (for example a copy of the messaging framework or the ICP deck);
  - the named deals and accounts in the local private-rules file (deny_terms), which never leaves the author's machine.
Public competitor excerpts (block quotes) are allowed to name their own customers.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
PRIVATE = Path("~/.config/persona-committee/private-rules.json").expanduser()
SECRETS = [r"tvly-[A-Za-z0-9_-]{16,}", r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}", r"gh[pousr]_[A-Za-z0-9]{30,}",
           r"xox[abpr]-[A-Za-z0-9-]{10,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"AKIA[0-9A-Z]{16}"]
INTERNAL = [r"\[internal:", r"odin-raven", r"granola\.ai/d/", r"slack\.com/archives/", r"FOR INTERNAL USE ONLY",
            r"Internal use only"]
SKIP = (".png", ".jpg", ".jpeg", ".gif", ".ico", ".pdf")
# files that may legitimately name these patterns (this checker and its tests)
SELF = {"skills/persona-committee/scripts/publish_check.py", "skills/persona-committee/scripts/build_personas.py",
        "skills/persona-committee/scripts/persona_page.py",
        "skills/persona-committee/committee/render.py"}  # render.py labels every report "Internal use only"


LIBRARY = "skills/persona-committee/data/competitors/"
PERSONAS = "skills/persona-committee/data/personas/"


def _terms(terms, kind):
    return [(re.compile(r"(?<![A-Za-z0-9])" + re.escape(t) + r"(?![A-Za-z0-9])"), kind) for t in terms]


def rules():
    """Three rule sets. Everything: secrets, internal sources, named deals. Personas: also internal deal details
    (process words such as Slack or redlines that are normal elsewhere in the repo). Competitor library: it quotes
    public pages that name their own customers, so it is checked for internal Nebius guidance instead."""
    pr = json.loads(PRIVATE.read_text()) if PRIVATE.exists() else {}
    base = [(re.compile(p), "secret") for p in SECRETS] + [(re.compile(p, re.I), "internal source") for p in INTERNAL]
    general = base + _terms(pr.get("deny_terms", []), "named deal or account")
    personas = general + _terms(pr.get("persona_deny", []), "internal deal detail")
    library = base + _terms(pr.get("library_deny", []), "internal account guidance")
    return (general, personas, library), bool(pr)


def scan_text(name, text, pats):
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        quoted = line.lstrip().startswith(">")
        for rx, kind in pats:
            if kind in ("named deal or account", "internal account guidance") and quoted:
                continue
            if rx.search(line):
                hits.append(f"{name}:{n}: {kind}: {line.strip()[:110]}")
    return hits


def tree_files():
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=REPO,
                         capture_output=True, text=True).stdout.split("\n")
    return [f for f in out if f and not f.endswith(SKIP) and f not in SELF]


def main():
    (general, personas, library), have_deny = rules()
    pick = lambda f: library if f.startswith(LIBRARY) else personas if f.startswith(PERSONAS) else general  # noqa: E731
    hits = []
    for f in tree_files():
        p = REPO / f
        if p.is_file():
            hits += scan_text(f, p.read_text(encoding="utf-8", errors="ignore"), pick(f))
    if "--history" in sys.argv:
        log = subprocess.run(["git", "log", "-p", "HEAD", "--no-color"], cwd=REPO, capture_output=True, text=True).stdout
        commit, path = "", ""
        for line in log.splitlines():
            if line.startswith("commit "):
                commit = line.split()[1][:8]
            elif line.startswith("+++ b/"):
                path = line[6:]
            elif line.startswith("+") and not line.startswith("+++") and path not in SELF and not path.endswith(SKIP):
                hits += [h.replace("history:1:", f"history {commit} {path}: ") for h in scan_text("history", line[1:], pick(path))]
    if not have_deny:
        print("Note: no local private-rules file, so named deals were not checked. Only the maintainer has it.")
    if hits:
        print(f"BLOCKED: {len(hits)} finding(s)\n" + "\n".join(dict.fromkeys(hits)))
        raise SystemExit(1)
    print("Clean: no secrets, internal sources or named deals found.")


if __name__ == "__main__":
    main()
