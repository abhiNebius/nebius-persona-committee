"""Live read of nebius.com: blog posts and press releases, fetched at run time.

No local corpus and no API key. Three public sources, read fresh on every run:
  1. nebius.com/blog       the newest posts, with dates and summaries
  2. nebius.com/newsroom   every press release and featured post, with dates
  3. nebius.com sitemap    every blog and newsroom URL, so older posts can still be found by topic

Pages are fetched over plain HTTPS and reduced to their article text. Listings are always fetched fresh, so a post
published minutes ago is found; a page's text is cached for at most an hour (page_cache_hours) so reruns are quick.
"""
import hashlib
import html
import json
import re
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser

from . import config as C

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (persona-committee)"
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
SKIP_TAGS = {"script", "style", "noscript", "svg", "nav", "footer", "form", "button"}
# site chrome inside <main>: breadcrumbs, related-post cards, sidebars, CTAs, banners
SKIP_CLASSES = ("pc-header-breadcrumbs", "bc-post-card", "Footer_wrap", "bc-prompt", "bc-layout__right-col", "bc-cta__card",
                "Header_root", "pc-addons-footer")
BLOCK = {"p", "div", "li", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "section", "article", "blockquote", "table", "ul", "ol"}


def _clean(text):
    text = html.unescape(re.sub(r"<[^>]+>", "", text or "")).replace("\xa0", " ")
    return re.sub(r"\s+", " ", text).strip()


class _Article(HTMLParser):
    """Collects the readable text inside <main>, dropping scripts and site chrome."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.skip_at, self.in_main, self.parts, self.meta = [], None, 0, [], {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta":
            key = a.get("property") or a.get("name")
            if key and a.get("content"):
                self.meta.setdefault(key, a["content"])
            return
        if tag in VOID:
            if tag == "br" and self.in_main and self.skip_at is None:
                self.parts.append("\n")
            return
        self.stack.append(tag)
        if tag == "main":
            self.in_main += 1
        if self.skip_at is None and (tag in SKIP_TAGS or any(c in (a.get("class") or "") for c in SKIP_CLASSES)):
            self.skip_at = len(self.stack)

    def handle_endtag(self, tag):
        if tag in VOID or tag not in self.stack:
            return
        while self.stack:
            t = self.stack.pop()
            if self.skip_at is not None and len(self.stack) < self.skip_at:
                self.skip_at = None
            if t == "main":
                self.in_main -= 1
            if t in BLOCK and self.in_main and self.skip_at is None:
                self.parts.append("\n\n")
            if t == tag:
                break

    def handle_data(self, data):
        if self.in_main and self.skip_at is None:
            self.parts.append(data)

    def text(self):
        raw = "".join(self.parts).replace("\xa0", " ")
        paras = [re.sub(r"[ \t]+", " ", p).strip() for p in re.split(r"\n\s*\n", raw)]
        return "\n\n".join(p for p in paras if p)


MONTHS = {m: i for i, m in enumerate(("january february march april may june july august september october november "
                                       "december").split(), 1)}


def _dateline(text):
    """Press releases carry their date in the first lines ('Amsterdam, September 10, 2025'), not in a meta tag."""
    m = re.search(r"\b(" + "|".join(MONTHS) + r")\s+(\d{1,2}),\s+(20\d\d)\b", text[:400], re.I)
    return f"{m.group(3)}-{MONTHS[m.group(1).lower()]:02d}-{int(m.group(2)):02d}" if m else ""


def _next_data(page):
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', page, re.S)
    try:
        return json.loads(m.group(1)) if m else {}
    except json.JSONDecodeError:
        return {}


class Site:
    def __init__(self, cfg):
        w = cfg.get("website", {})
        self.base = "https://" + cfg["paths"].get("nebius_domain", "nebius.com")
        self.cache_hours = w.get("page_cache_hours", 1)
        self.max_fetch = w.get("max_pages_per_run", 40)
        self.cache = C.path(cfg, "cache_dir") / "nebius-site"
        self.cache.mkdir(parents=True, exist_ok=True)
        self.errors, self.fetched, self.cached = [], 0, 0

    # -- http ----------------------------------------------------------------
    def _get(self, url, timeout=30):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/xml"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", errors="ignore")
        except (urllib.error.URLError, TimeoutError, ValueError) as e:
            self.errors.append(f"{url}: {e}")
            return ""

    # -- listings (always fresh) ----------------------------------------------
    def index(self):
        """Every blog post and press release Nebius lists, newest first: url, title, date, kind, summary."""
        docs = {}

        def put(url, title, date, kind, summary=""):
            url = url if url.startswith("http") else self.base + url
            cur = docs.get(url)
            if cur is None or (date and not cur["date"]):
                docs[url] = {"url": url, "title": _clean(title), "date": (date or "")[:10], "kind": kind,
                             "summary": _clean(summary)}

        blog = _next_data(self._get(self.base + "/blog"))
        for it in blog.get("props", {}).get("pageProps", {}).get("initialListing", {}).get("items", []):
            put(it.get("url") or "/blog/posts/" + it.get("slug", ""), it.get("title", ""), it.get("date"), "blog",
                it.get("description", ""))
        news = _next_data(self._get(self.base + "/newsroom"))
        state = news.get("props", {}).get("pageProps", {}).get("__APOLLO_STATE__", {})
        root = state.get("ROOT_QUERY", {})
        for key, refs in root.items():
            if not isinstance(refs, list):
                continue
            kind = "press release" if key.startswith("press_releases") else "blog" if key.startswith("blog_posts") else None
            if not kind:
                continue
            for ref in refs:
                o = state.get(ref.get("__ref", ""), {}) if isinstance(ref, dict) else {}
                slug = o.get("name") or o.get("slug")
                if slug:
                    put(("/newsroom/" if kind == "press release" else "/blog/posts/") + slug, o.get("title", slug),
                        o.get("date"), kind)
        sm = self._get(self.base + "/server-sitemap.xml")
        for url in re.findall(r"<loc>(https?://[^<]+/(?:blog/posts|newsroom)/[^<]+)</loc>", sm):
            slug = url.rstrip("/").rsplit("/", 1)[-1]
            put(url, slug.replace("-", " "), "", "press release" if "/newsroom/" in url else "blog")
        return sorted(docs.values(), key=lambda d: d["date"] or "0000", reverse=True)

    # -- pages (cached briefly) ----------------------------------------------
    def page(self, url):
        cf = self.cache / (hashlib.sha1(url.encode()).hexdigest() + ".json")
        if cf.exists() and time.time() - cf.stat().st_mtime < self.cache_hours * 3600:
            self.cached += 1
            return json.loads(cf.read_text())
        raw = self._get(url)
        if not raw:
            return None
        self.fetched += 1
        p = _Article()
        try:
            p.feed(raw)
        except Exception as e:  # malformed markup: keep what was parsed
            self.errors.append(f"{url}: parse {e}")
        text = p.text()
        out = {"url": url, "title": _clean(p.meta.get("og:title", "")),
               "date": (p.meta.get("article:published_time") or "")[:10] or _dateline(text),
               "summary": _clean(p.meta.get("description") or p.meta.get("og:description", "")), "text": text}
        cf.write_text(json.dumps(out))
        return out

    def pages(self, urls, workers=8):
        urls = list(dict.fromkeys(urls))[: self.max_fetch]
        with ThreadPoolExecutor(max_workers=workers) as ex:
            return [p for p in ex.map(self.page, urls) if p and p["text"]]

    def status(self):
        return {"fetched": self.fetched, "cache_hits": self.cached, "errors": self.errors[:5]}
