#!/usr/bin/env python3
"""Maintainer tool: copy the persona library into the skill, scrubbed for publication, with the ICP alignment added.

    python3 scripts/build_personas.py <source persona folder>

What it does to each persona file:
  - drops every sentence, table row or bullet sourced from internal deal records (Slack, meetings, email);
  - turns any other internal citation into a neutral "(Nebius internal research)" note;
  - drops Evidence Ledger entries for internal deal records;
  - adds an "ICP Alignment" section from data/icp-alignment.json.
Then run scripts/publish_check.py before committing.
"""
import json
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL))
from committee.config import private_rules  # noqa: E402
OUT = SKILL / "data" / "personas"
DEAL_SOURCE = re.compile(r"\[internal:\s*odin-raven[^\]]*\]", re.I)
OTHER_INTERNAL = re.compile(r"\[internal:[^\]]*\]", re.I)
SENT = re.compile(r"(?<=[.!?\"”)])\s+(?=[A-Z\"“(*])")


# Named deals and internal process details (kept in the local private-rules file, never in the repo)
DENY = [re.compile(r"(?<![A-Za-z0-9])" + re.escape(t) + r"(?![A-Za-z0-9])") for t in private_rules().get("deny_terms", []) + private_rules().get("persona_deny", [])]


def _bad(text):
    return bool(DEAL_SOURCE.search(text) or OTHER_INTERNAL.search(text)) or any(d.search(text) for d in DENY)


# Whole blocks that hold internal evidence: dropped, not filtered sentence by sentence
DROP_SECTIONS = ("### Internal", "### Known unknowns")
LEDGER = "## Evidence Ledger"


CITE_IDS = re.compile(r"Cite evidence IDs from[^)]*\)")


def scrub_line(line):
    # evidence-ID ranges point into the internal ledger entries that were removed
    line = CITE_IDS.sub("Cite the public sources listed in your persona document", line)
    if not _bad(line):
        return line
    if line.lstrip().startswith("|"):
        return None  # table row sourced from deal records
    m = re.match(r"^(\s*(?:[-*]|\d+\.)\s+|\s*)", line)
    lead, body = m.group(1), line[m.end():]
    kept = [s for s in SENT.split(body) if not _bad(s)]
    if not kept or (lead.strip() and len(kept) < len(SENT.split(body)) and not "".join(kept).strip()):
        return None
    out = lead + " ".join(kept).strip()
    return out if out.strip() and out.strip() not in ("-", "*") else None


def unwrap_fences(lines):
    """Inside ``` blocks, sentences wrap across physical lines. Join each paragraph (or list item) onto one line so
    sentence-level scrubbing never leaves half a sentence behind."""
    out, in_fence, buf = [], False, []

    def flush():
        if buf:
            out.append(" ".join(s.strip() for s in buf))
            buf.clear()

    for line in lines:
        if line.lstrip().startswith("```"):
            flush()
            in_fence = not in_fence
            out.append(line)
        elif not in_fence:
            out.append(line)
        elif not line.strip():
            flush()
            out.append(line)
        elif re.match(r"^\s*(?:[-*]|\d+\.)\s", line) or line.isupper() or line.rstrip().endswith(":") and not buf:
            flush()
            buf.append(line)
        else:
            buf.append(line)
    flush()
    return out


def scrub_blocks(lines):
    """Drop internal sub-blocks, keep only public (linked) Evidence Ledger entries."""
    out, skip, in_ledger = [], None, False
    for line in lines:
        if line.startswith("## "):
            skip, in_ledger = None, line.startswith(LEDGER)
        elif line.startswith("### "):
            skip = line if line.startswith(DROP_SECTIONS) else None
        elif re.match(r"^\*(Internal|Inside Nebius)\b", line):
            skip = line  # an italic "*Internal (...)*" sub-block inside a section
        elif skip and skip.startswith("*") and line.strip() and not line.lstrip().startswith(("-", "*", ">")):
            skip = None  # the italic sub-block ends at the next paragraph
        if skip:
            continue
        if in_ledger and re.match(r"^\s*(?:[-*]|\d+\.|[A-Z]\d+\.)", line) and "http" not in line:
            continue
        out.append(line)
    return out


# Hand repairs for sentences the scrub left incomplete (file prefix, broken text, repaired text).
# Kept here so a rebuild reproduces them.
FIXES = [
    ("P01", "The applied research lead joins for post-training.",
     "**Who they pull in.** The head of infrastructure or platform lead joins early; the applied research lead joins for post-training."),
    ("P01", "(Note for marketers: the bracketed items and the API-format claims are placeholders.\n",
     "(Note for marketers: the bracketed items and the API-format claims are placeholders.)\n"),
    ("P02", 'because the model is his. Rather than managed inference" Some creators', "because the model is his. Some creators"),
    ("P02", ', and Photoroom\'s CTO said Nebius was "the only one who could provide multi-month training runs without a single '
            'interruption" Mixed:', ". Mixed:"),
    ("P09", " What slows it on the Nebius side is real and recorded.", ""),
    ("P11", "Campbell will not let that happen on his side. He wants his reliability team on the first technical call.",
     "Campbell wants his reliability team on the first technical call."),
]


def icp_section(a, source):
    return ("## ICP Alignment\n\n"
            f"*From {source}*\n\n"
            f"- **ICP segments:** {a['segments']}\n"
            f"- **ICP persona cluster:** {a['cluster']}\n"
            f"- **Workload:** {a['workload']}\n"
            f"- **Trigger events (ICP):** {a['triggers']}\n"
            f"- **Pain points (ICP):** {a['pains']}\n"
            f"- **Nebius fit they will test:** {a['tests']}\n")


def build(src):
    icp = json.loads((SKILL / "data" / "icp-alignment.json").read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    report = []
    for f in sorted(Path(src).expanduser().glob("P[0-9][0-9] *.md")):
        pid = f.name[:3]
        lines, dropped = [], 0
        raw = unwrap_fences(f.read_text(encoding="utf-8").splitlines())
        blocks = scrub_blocks(raw)
        dropped += len(raw) - len(blocks)
        for line in blocks:
            new = scrub_line(line)
            if new is None:
                dropped += 1
                continue
            lines.append(new)
        text = "\n".join(lines).rstrip() + "\n"
        if pid in icp:
            sec = icp_section(icp[pid], icp["_source"])
            # place it before the Agent Instructions, so readers see it with the profile
            text = text.replace("\n## Agent Instructions", "\n" + sec + "\n## Agent Instructions", 1) \
                if "\n## Agent Instructions" in text else text + "\n" + sec
        for prefix, old, new in FIXES:
            if f.name.startswith(prefix) and old in text:
                text = text.replace(old, new)
        (OUT / f.name).write_text(text, encoding="utf-8")
        report.append(f"{f.name}: dropped {dropped} deal-sourced lines")
    print("\n".join(report))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    build(sys.argv[1])
