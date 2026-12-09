# Changelog

Persona Committee: a synthetic buying committee that reviews Nebius messaging before it ships. This repository starts a clean history at v2.0.0; v1 history is kept privately by the maintainer.

## Unreleased

- **Tavily is stated as required.** The README, SKILL.md, `install.sh` and `committee.py doctor` now say the Tavily key is required and give the steps for Nebius employees to get one through Microsoft SSO. The README no longer says the fact sweep needs "no API key": nebius.com is read directly, and the Tavily key adds a live search on top.

## 2.0.1 (2026-11-06): review fixes

From the platform-team review checklist run on 2.0.0:
- **Persona prompts whole again.** Wrapped lines inside prompt blocks are joined before scrubbing, so no prompt is cut mid-sentence (Inference Engineer Ingrid and AI Engineer Alan were truncated).
- **Fragments repaired.** Sentences the scrub left incomplete are fixed, and public quotes that had lost their attribution (Cursor's pricing post) have it back. The repairs live in `build_personas.py`, so a rebuild reproduces them.
- **Docs say exactly what ships.** The README, `framework.py` and the Confluence page generator now state that the personas carry no internal deal evidence, and that the writer rules and playbooks summarize internal messaging guidance (for Nebius use only). The install command and clone URL are fixed.
- Writer house rules renumbered; the competitor library name scrub fixed.

## 2.0.0 (2026-11-06): ready for the team

Prepared for the PMM rollout at the November 17 all hands, then company-wide use for strategic asset creation. Built to pass the platform team's skill review checklist (confidentiality, security, instructions, functionality, usefulness, publication readiness).

### Sources are now live, and nothing internal is stored in the repo
- **Nebius blog and newsroom, read live on every run** (`committee/website.py`). The nebius.com blog and newsroom listings (about 365 posts and press releases, with dates) are fetched fresh each run, then the full text of the pages that matter for the asset: every post from the last 30 days, the best topic matches (newer posts weighted up), and anything a live Tavily search of nebius.com finds. Page text is cached for at most one hour. No local corpus, no scraper, and no key beyond Tavily. Replaces the local blog corpus and its daily refresh job.
- **Official messaging framework, read at run time** (`committee/framework.py`). The only messaging source is *Messaging framework 2.0* in the Nebius Marketing Library. It is internal, so it never enters the repo: at the start of a run the agent reads it from SharePoint with the user's own Microsoft 365 access (or asks the user to download it) and passes the text to `committee.py framework set`. The copy lives in the user's cache and is reloaded after 24 hours. Reports state which version they checked against. Replaces the two framework copies read from the author's notes.
- **Report method line** now states how many nebius.com pages were listed and read, the newest post date, and when the framework was loaded. A banner appears if nebius.com could not be read or the framework was not loaded.

### Personas ship with the skill, scrubbed and aligned to the ICP
- The 11 personas now ship in `data/personas/` instead of being read from the author's machine, so the skill works for anyone who installs it.
- **Scrubbed for publication** (`scripts/build_personas.py`): internal sub-blocks and every sentence citing an internal source are removed, evidence ledgers keep only entries with a public link, and sentences naming deals or internal process are dropped. A line-by-line review of all 11 files followed. About 10% of the text was removed; public linked quotes, public customer stories and synthetic commentary remain.
- **ICP Alignment** section added to every persona from the PMM Ideal Customer Profile (v.261001): ICP segment and persona cluster, workload, trigger events, pain points and the Nebius fit claims the persona will test. Reviewers see it, so relevance is judged against the ICP. The ICP has no dedicated security or procurement persona; those two personas say so.

### Writer rules built in; the personal writer skill no longer ships
- The committee now carries only what its rewrite step uses (`writer/`): company-wide house rules grounded in the official framework, media and entertainment additions that load only for M&E assets (asset type 03), the non-negotiables, and the lint script.
- The separate `nebius-marketing-writer` skill was removed from the package: it depended on the author's local paths and tools and triggered automatically on everyday requests.

### Competitor library ships with the skill
- `data/competitors/`: 309 verbatim competitor excerpts and 18 asset-type playbooks (`scripts/build_library.py`). Public excerpts are kept as published; internal Nebius guidance about specific accounts and author-specific text were removed.

### Safety and publication hygiene
- **`scripts/publish_check.py [--history]`** blocks secrets, internal citations and sources, documents marked internal-only, and named deals or accounts, in the working tree and in git history. Must pass before any push or marketplace upload.
- **Account-specific rules live outside the repo**, in the maintainer's `~/.config/persona-committee/private-rules.json`. The writer, the lint and the checks load them when present; `doctor` warns when they are missing.
- **"What leaves this machine"** documented in SKILL.md: the asset goes to the host model under the user's login, short topic queries go to Tavily, nebius.com is read anonymously, the framework is read with the user's own access.
- **LICENSE:** proprietary to Nebius.

### Setup
- **`committee.py doctor`** checks personas, competitor library, writer rules, private rules, engine, Tavily key, nebius.com and the framework, and prints a plain fix for each problem.
- **`committee.py framework status | set`** manages the run-time framework copy.
- Default report folder for new users: `~/Documents/Persona Committee Reports`.
- Verified in a clean environment (empty home folder): everything the skill needs loads from the repository alone.

### Measured
- Full 11-persona run on the nebius.com homepage (2026-11-06): about 5 minutes plus the checkpoint, 55 model calls, about $3; 31 nebius.com pages read live. The fact sweep's first standing fact was the ClusterMAX 3.0 Platinum rating.

## 1.x (2026-09-30 to 2026-10-29): first build, kept in the private v1 history

- **1.0:** market pulse, private scoring, blind competitor test, debate, rewrites, HTML report.
- **Nebius fact sweep** added after a report contradicted Nebius's published record (ClusterMAX).
- **Report redesign:** three parts (the score, the conversation, the rewrites) with an annotated asset, a message-by-persona grid and value-pillar coverage; everything else in an appendix.
- **Slack-style conversation**, scores labeled out of 7, every source link captured in a per-run file and a running ledger.
- **Rewrite rules** from a PMM review: word limits per element, one claim and one proof per line.
- **Nebius voice** for rewrites and report prose (title, one flowing sentence, proof in a stat tile).
- **Persona icons** and a Confluence persona page.
- **Freshness safeguards** for the local blog corpus (since replaced by the live nebius.com read in 2.0.0).
