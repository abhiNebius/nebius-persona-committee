"""The Nebius fact sweep: what Nebius itself has published, checked before the committee meets.

Sources, all read at run time (nothing is stored in this repository or kept as a local corpus):
  1. nebius.com, live: the blog and newsroom listings, plus the full text of the posts that matter for this asset
     (every post from the last 30 days, the best topic matches, and anything a live Tavily search of nebius.com finds).
  2. The official messaging framework, read from SharePoint with the user's own access (see framework.py).

Output, per message in the asset: supporting facts (verbatim sentences, dated, linked), plus
published proof the asset does not use. The moderator, judge and writer use it so the report never
states something false about Nebius. The personas never see it: they react only to the page.
"""
import math
import re
from collections import Counter
from datetime import datetime

from . import framework as FW
from .util import arr, norm, obj, s, untrusted
from .website import Site

STOP = set("""a an the and or of to in on for with by at from as is are was were be been it its this that these those
we our you your they their them he she his her not no but if then than so such can will would should could into over
under about more most less very just also all any each other new now use using used via per vs how what when where which
who why nebius ai""".split())


def _tokens(text):
    return [w for w in re.findall(r"[a-z0-9][a-z0-9.+-]*", text.lower()) if w not in STOP and len(w) > 1]


class Corpus:
    """Passages from the pages fetched for this run, plus the messaging framework, searchable with BM25."""

    def __init__(self, docs, framework_text="", framework_name="Messaging framework"):
        self.passages = []
        for d in docs:
            for chunk in _chunks(d["text"]):
                self.passages.append({"title": d["title"], "url": d["url"], "date": d.get("date", ""),
                                      "kind": d.get("kind", "blog"), "text": chunk})
        # the framework carries the approved positioning and proof points (customer stories, stats) too
        for chunk in _chunks(framework_text):
            self.passages.append({"title": framework_name, "url": "", "date": "", "kind": "messaging framework", "text": chunk})
        self._index()

    def _index(self):
        self.tf = [Counter(_tokens(p["title"] + " " + p["text"])) for p in self.passages]
        self.df = Counter(t for tf in self.tf for t in tf)
        self.n = len(self.passages)
        self.avgdl = (sum(sum(tf.values()) for tf in self.tf) / self.n) if self.n else 1

    def newest(self):
        dates = [p["date"] for p in self.passages if re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.get("date") or "")]
        return max(dates) if dates else None

    def recent(self, query, days=30, per_doc=1, today=None):
        """The best-matching passage from every post published in the last `days` days, newest first."""
        today = today or datetime.now()
        best = {}
        q = set(_tokens(query))
        for i, p in enumerate(self.passages):
            try:
                age = (today - datetime.strptime(p["date"], "%Y-%m-%d")).days
            except (ValueError, TypeError):
                continue
            if age > days:
                continue
            sc = sum(self.tf[i][t] for t in q)
            if p["url"] not in best or sc > best[p["url"]][0]:
                best[p["url"]] = (sc, p)
        return [p for _, p in sorted(best.values(), key=lambda x: x[1]["date"], reverse=True)]

    def search(self, query, k=6, today=None):
        if not self.n:
            return []
        q = set(_tokens(query))
        today = today or datetime.now()
        scored = []
        for i, tf in enumerate(self.tf):
            dl = sum(tf.values()) or 1
            sc = 0.0
            for t in q:
                if t in tf:
                    idf = math.log(1 + (self.n - self.df[t] + 0.5) / (self.df[t] + 0.5))
                    sc += idf * tf[t] * 2.2 / (tf[t] + 1.2 * (0.25 + 0.75 * dl / self.avgdl))
            if sc <= 0:
                continue
            d = self.passages[i]["date"]
            try:
                age = (today - datetime.strptime(d, "%Y-%m-%d")).days
                sc *= 1.6 if age <= 90 else 1.3 if age <= 180 else 1.0 if age <= 365 else 0.7
            except ValueError:
                pass
            scored.append((sc, i))
        return [self.passages[i] for _, i in sorted(scored, reverse=True)[:k]]


def _chunks(body, target=110):
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if len(p.strip()) > 60 and not p.strip().startswith(("![", "|---"))]
    out, buf = [], ""
    for p in paras:
        buf = (buf + "\n\n" + p).strip()
        if len(buf.split()) >= target:
            out.append(buf)
            buf = ""
    if buf:
        out.append(buf)
    return out


FACTS_SCHEMA = obj(
    supports=arr(obj(claim_id=s(), passage_id=s(),
                     fact=s("One plain sentence stating the published fact that supports or sharpens this message"),
                     quote=s("The exact sentence from the passage that proves it, copied character for character"))),
    unused=arr(obj(passage_id=s(), fact=s("One plain sentence"),
                   quote=s("The exact sentence from the passage, copied character for character"),
                   pillar=s(enum=["build_faster", "scale_with_confidence", "own_your_intelligence", "none"]),
                   why=s("One sentence: why this proof would make the asset stronger"))),
    standing_facts=arr(obj(passage_id=s(), fact=s("A current, checkable fact about Nebius a reviewer must not contradict"),
                           quote=s("The exact sentence from the passage"))),
)


def _age(date):
    try:
        return (datetime.now() - datetime.strptime(date, "%Y-%m-%d")).days
    except (TypeError, ValueError):
        return None


STANDING = ("SemiAnalysis ClusterMAX rating Platinum", "MLPerf results record", "data center capacity power owned",
            "customer story results", "Token Factory launch", "security compliance certification SOC 2 ISO")


def _pick(index, query_text, recent_days, k_topic=16):
    """Which nebius.com pages to read for this asset: every post from the last `recent_days`, then the best topic
    matches on title and summary (newer posts weighted up), so older but relevant posts are still found."""
    recent, scored = [], []
    q = set(_tokens(query_text))
    for d in index:
        age = _age(d["date"])
        if age is not None and age <= recent_days:
            recent.append(d["url"])
            continue
        words = Counter(_tokens(d["title"] + " " + d["summary"] + " " + d["url"].rsplit("/", 1)[-1].replace("-", " ")))
        sc = sum(1 for t in q if t in words)
        if sc:
            sc *= 1.6 if age is not None and age <= 90 else 1.3 if age is not None and age <= 180 else 1.0 if age is None or age <= 365 else 0.7
            scored.append((sc, d["url"]))
    return recent, [u for _, u in sorted(scored, reverse=True)[:k_topic]]


def sweep(cfg, engine, tav, meta):
    site = Site(cfg)
    recent_days = cfg.get("pulse", {}).get("recent_days", 30)
    index = site.index()
    topic = " ".join([meta.get("summary", "")] + (meta.get("topics") or []))
    query_text = " ".join([topic] + [c["text"] + " " + c.get("label", "") for c in meta["claims"]
                                     if c["id"] != meta["canary_id"]] + list(STANDING))
    recent_urls, topic_urls = _pick(index, query_text, recent_days)
    # live search of nebius.com: blog, newsroom and the asset's own topic (catches pages the listings missed)
    live = []
    if tav.available:
        dom = [cfg["paths"].get("nebius_domain", "nebius.com")]
        queries = ["Nebius blog post", "Nebius press release announcement", (meta.get("topics") or [meta.get("summary", "")])[0]]
        for q in queries:
            for r in tav.search(q, days=cfg["tavily"]["news_days"], domains=dom, topic="general", max_results=8):
                if r["url"] not in live and ("/blog/" in r["url"] or "/newsroom/" in r["url"]):
                    live.append(r["url"])
    kinds = {d["url"]: d["kind"] for d in index}
    docs = site.pages(recent_urls[:12] + live + topic_urls)
    for d in docs:
        d["kind"] = kinds.get(d["url"], "press release" if "/newsroom/" in d["url"] else "blog")
        if d["url"] in live and d["url"] not in recent_urls and d["url"] not in topic_urls:
            d["kind"] = "nebius.com (live)"
    fw_status = FW.status(cfg)
    corpus = Corpus(docs, FW.text(cfg), fw_status.get("name") or "Messaging framework")
    pool, seen = {}, set()

    def add(p):
        key = (p["url"], p["text"][:80])
        if key in seen:
            return
        seen.add(key)
        pid = f"N{len(pool) + 1}"
        pool[pid] = dict(p, id=pid)

    for c in meta["claims"]:
        if c["id"] == meta["canary_id"]:
            continue
        for p in corpus.search(c["text"] + " " + c.get("label", ""), k=4):
            add(p)
    # standing facts buyers often get wrong: third-party ratings, capacity, customers, launches
    for q in STANDING:
        for p in corpus.search(q, k=2):
            add(p)
    # every post from the last N days gets a look, so the newest announcements are never outranked by older ones
    recent = corpus.recent(topic, days=recent_days)
    for p in recent[:10]:
        add(p)
    dated = [d["date"] for d in index if d["date"]]
    newest = max(dated) if dated else None
    fresh = {"newest": newest, "age_days": _age(newest), "listed": len(index), "read": len(docs),
             "recent_posts": len(recent_urls), "live_new": len(live), "site": site.status(),
             "framework": fw_status}
    if not pool:
        return {"pool": {}, "supports": [], "unused": [], "standing": [], "corpus_size": corpus.n, "live": len(live), "freshness": fresh}

    claims = "\n".join(f"{c['id']} [{c.get('label', '')}; pillar {c.get('pillar', 'none')}]: {c['text']}"
                       for c in meta["claims"] if c["id"] != meta["canary_id"])
    passages = "\n\n".join(f"{pid} | {p['kind']} | {p['date'] or 'recent'} | {p['title']}\n" + untrusted(p["url"], p["text"][:1200])
                           for pid, p in pool.items())
    system = ("You are a Nebius product marketing fact-checker. From the passages Nebius itself has published, pick the facts "
              "that support or sharpen each message in the asset, the strongest published proof the asset does not use, and "
              "standing facts about Nebius that any reviewer must not contradict (ratings, certifications, capacity, named "
              "customers, launches). Prefer the newest passage when two conflict. Every quote must be copied exactly from its "
              "passage. Value pillars: build_faster (dev-first, frontier-ready), scale_with_confidence (predictable capacity, "
              "performance, economics), own_your_intelligence (open-model choice, full-stack control). No em-dashes.")
    out = engine.run(system, f"ASSET MESSAGES\n{claims}\n\nNEBIUS-PUBLISHED PASSAGES\n{passages}", FACTS_SCHEMA,
                     tier="deep", label="nebius:facts")

    def ok(x):
        p = pool.get(x["passage_id"])
        return bool(p) and norm(x["quote"]).strip(" .\"'")[:120] in norm(p["text"])

    return {"pool": pool, "corpus_size": corpus.n, "live": len(live), "freshness": fresh,
            "supports": [x for x in out["supports"] if ok(x)],
            "unused": [x for x in out["unused"] if ok(x)][:6],
            "standing": [x for x in out["standing_facts"] if ok(x)][:8]}


def brief(facts):
    """Short text block of verified Nebius facts for moderator, grader, judge and writer prompts."""
    rows = []
    for x in facts.get("standing", []) + facts.get("unused", []) + facts.get("supports", []):
        p = facts["pool"].get(x["passage_id"], {})
        rows.append(f"{x['passage_id']} ({p.get('date') or 'recent'}, {p.get('kind', '')}): {x['fact']}")
    return "\n".join(dict.fromkeys(rows)) or "none found"
