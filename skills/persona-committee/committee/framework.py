"""The official Nebius messaging framework, read from SharePoint at run time.

The framework is an internal document, so the document itself is never stored in this repository. Before each run the host
agent (Claude Code or Codex) reads it with the user's own Microsoft 365 access and hands the text to
`committee.py framework set`. The copy lives only in the user's cache and is refreshed when it is older
than `max_age_hours`. See SKILL.md, step 0.
"""
import json
import re
from datetime import datetime
from pathlib import Path

from . import config as C


def _dir(cfg):
    d = C.path(cfg, "cache_dir") / "messaging"
    d.mkdir(parents=True, exist_ok=True)
    return d


def status(cfg):
    fw = cfg.get("messaging_framework", {})
    meta_f = _dir(cfg) / "framework.json"
    meta = json.loads(meta_f.read_text()) if meta_f.exists() else {}
    age = None
    if meta.get("fetched_at"):
        age = round((datetime.now() - datetime.fromisoformat(meta["fetched_at"])).total_seconds() / 3600, 1)
    limit = fw.get("max_age_hours", 24)
    return {"name": fw.get("name"), "share_url": fw.get("share_url"), "sharepoint_uri": fw.get("sharepoint_uri"),
            "loaded": bool(meta), "fetched_at": meta.get("fetched_at"), "source": meta.get("source"),
            "chars": meta.get("chars", 0), "age_hours": age, "max_age_hours": limit,
            "fresh": age is not None and age <= limit}


def set_text(cfg, src, source):
    text = Path(src).expanduser().read_text(encoding="utf-8", errors="ignore")
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    if len(text) < 2000:
        raise SystemExit(f"{src} has only {len(text)} characters. Read every page of the framework, then try again.")
    d = _dir(cfg)
    (d / "framework.md").write_text(text + "\n", encoding="utf-8")
    meta = {"fetched_at": datetime.now().isoformat(timespec="seconds"), "source": source, "chars": len(text)}
    (d / "framework.json").write_text(json.dumps(meta, indent=2))
    return status(cfg)


def text(cfg):
    f = _dir(cfg) / "framework.md"
    return f.read_text(encoding="utf-8") if f.exists() else ""


def label(cfg):
    st = status(cfg)
    if not st["loaded"]:
        return None
    return f"{st['name']} (read {st['fetched_at'][:10]})"
