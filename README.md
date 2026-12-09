![Nebius Persona Committee](docs/assets/header.png)

# Nebius Persona Committee

**Skill name: `persona-committee`.** In Claude Code or Codex, invoke it with `/persona-committee` or just ask "run the committee on ...".

A synthetic buying committee for Nebius marketing. Hand it a piece of messaging and it tells you, before the copy ships, how the people who build with, approve and sign for AI infrastructure would react, what they would object to, how the copy compares with competitors, and what to write instead.

It ships as **one skill for Claude Code and Codex**, `persona-committee`, with the copywriter's rules built in (`writer/`): company-wide house rules grounded in the official framework, media and entertainment additions that load only for M&E assets, the non-negotiables and a lint script. One API key is required: Tavily (see [Get a Tavily key](#get-a-tavily-key-required)). No custom GPTs, no servers, no Python packages to install.

> **Internal use.** The personas are built from public quotes and research, scrubbed of internal deal evidence. The writer rules, playbooks and ICP alignment summarize internal Nebius messaging guidance, so the repository and its reports are for Nebius use only.

---

## Why this exists

Marketing needed a fast, repeatable way to hear buyer objections before a campaign launches. A first version as two custom GPTs (AI Builder, AI Buyer) proved the idea but hit hard limits:

| Limit of a custom GPT | What the committee does instead |
|---|---|
| One model plays one persona per chat. Playing several characters in one context makes them drift and blur | Every persona runs in its **own isolated model session**, in parallel |
| Knowledge files are frozen | A **Market Pulse** checks the live web before every run |
| No comparison with competitors | A **blind side-by-side test** and a claim-by-claim **overlap map** against 309 verbatim competitor excerpts plus live pages |
| Free-text answers, no scoring | Anchored 1 to 7 scores, a ranking, buyer vetoes, honesty checks |
| Advice only | Rewrites by the Nebius marketing writer, **re-voted blind** by the committee |
| Share a link | Install a folder into Claude Code or Codex |

## The committee

Eleven composite personas, each built from 25 to 45 real, linked quotes by people in that role (334 in total) and public research. They ship with the skill in `skills/persona-committee/data/personas/`, scrubbed for publication: any sentence sourced from internal deal records, or naming a deal, was removed (`scripts/build_personas.py`). Each persona also carries an **ICP Alignment** section from the PMM Ideal Customer Profile deck (v.261001): its ICP segment and persona cluster, workload, trigger events, pain points and the Nebius fit claims it will test. Reviewers read it, so relevance is judged against the ICP, not only the web research.

| Users (vote first) | Buyers (hold a credibility veto) |
|---|---|
| P01 Founder-CTO Farah | P07 CFO Clara |
| P02 Research Founder Randy | P08 CISO Cecil |
| P03 Platform Head Priya | P09 Procurement Head Paula |
| P04 GPU Engineer Gabe | P10 AI Executive Eva |
| P05 Inference Engineer Ingrid | P11 Compute Head Campbell |
| P06 AI Engineer Alan | |

Seating follows the deal motion: a Token Factory asset seats Farah, Priya, Ingrid and Alan; a capacity asset seats Randy, Gabe, Clara and Campbell; an enterprise asset seats Priya, Clara, Cecil, Paula and Eva; a brand asset seats everyone. Pricing and comparison pages add the commercial buyers.

## How it works

```mermaid
flowchart TD
    A[Asset: file, URL or pasted copy] --> P0
    subgraph P0[0. Market Pulse]
      C[Extract numbered claims + hidden canary line]
      S1[Tavily: each persona's own reading list, 30 days]
      S2[Tavily: market news, 30 days]
      S3[Tavily: competitor newsrooms, 90 days]
      S4[Tavily extract: competitor pages of the same asset type]
      G[Grade into dated, sourced items M1..Mn]
      C --> S1 & S2 & S3 & S4 --> G
    end
    P0 --> CP{Checkpoint: you approve, strike or add items}
    CP --> R1[1. Private reviews: one isolated session per persona, plus blind Vendor A/B/C test]
    R1 --> D[2. Debate: moderator picks 3 points, personas reply in turn, anonymized]
    D --> J[3. Judge: code computes scores, ranking, vetoes, canary, blind result; model writes the verdict]
    J --> W[4. Rewrite: writer rules + playbook + linter, then blind re-vote, max 2 rounds]
    W --> H[5. HTML report]
```

### 0a. Nebius fact sweep
Before anyone reviews the copy, the skill checks what Nebius itself has published, read live on every run (`committee/website.py` reads nebius.com directly over HTTPS, with no local corpus; the Tavily key adds a live search of nebius.com on top): the nebius.com blog and newsroom listings (about 365 posts and press releases with dates) and the full text of the pages that matter for this asset, namely every post from the last 30 days, the best topic matches on title and summary (newer posts weighted up), and anything a live Tavily search of nebius.com finds. It also reads the official messaging framework (below). For each message it builds a small pack of verified facts, each a sentence quoted exactly from a dated, linked Nebius source. The personas never see it (they react only to the page, like a buyer). The market check, the conversation planner, the judge and the writer do, so the report never states something false about Nebius, flags where a reviewer assumed wrong, and grounds every rewrite in published proof.

### 0b. Market Pulse: fixed identity, fresh knowledge
The personas' identity (what they are measured on, their veto, their voice) stays fixed in the persona file. What they *know* is refreshed on every run.

- **Claims.** A model breaks the asset into numbered claims, joining stat tiles with their captions ("112% better TCO for inference vs. AWS"). One deliberately weak **canary** line is hidden among them.
- **Where each persona reads.** Every persona has a reading list drawn from its file (Ingrid: Artificial Analysis, OpenRouter, vLLM GitHub, Latent Space; Clara: CFO Dive, WSJ, Mostly Metrics, Deloitte; Cecil: SecurityWeek, Dark Reading, CISO Series). Tavily searches those domains for the last 30 days with a role-specific query.
- **Competitors.** Tavily searches competitor newsrooms over 90 days and extracts the live competitor pages that match the asset type (a pricing page is compared with pricing pages). Each live page is diffed against its Sept 28 library snapshot, so the report can say "CoreWeave's homepage now leads with its Gartner rating."
- **Grading.** A model turns results into short items, each tied to one real result, a source tier (1 primary, 2 trade press, 3 forum sentiment, never fact) and the personas who would notice it. Items that do not trace to a result are dropped in code.
- **Checkpoint.** The brief (`pulse.md`) is shown for approval before any feedback. You can strike items or add your own.

### 1. Private reviews
Each seated persona runs in its own model session with: its agent instructions, its "what keeps me up at night" and real voice quotes, the scoring rubric, its own live items, the copy, the numbered claims, and a **blind comparison**: Nebius's claims and two competitors' verbatim copy, names removed, shuffled into Vendor A, B, C.

Each returns a 1 to 7 score and a one-line reason for **every message** (these fill the grid), scores on five criteria, the stopping objection and the deal stage it bites, whether they would take the meeting, one rewrite, one recommendation, and the blind ranking.

| Criterion | The question |
|---|---|
| Fits their job | Does it speak to the job they are trying to get done? |
| Believable | Would they believe it, and could they check it? |
| Meets the feeling | Does it address what they fear or want to feel? |
| Stands out | Is it different from what competitors say? |
| Clear | Can they tell what is offered, to whom, in one read? |

### 2. The conversation
After private scores are locked, a planner picks three Slack threads: the most disputed message, a live market or competitor moment, and a believability test where a buyer pushes on something users liked. A persona opens each thread by quoting the line; others reply by name, 4 to 6 turns, each its own model call that sees the thread so far. Style rules (`references/conversation-style.md`) keep messages short and human: no speeches, stacked questions, asides, the occasional "tbh". Scores were locked before the thread, so peer pressure cannot change the grid; any change of mind is shown.

### 3. Judge
Numbers are computed in code, never by a model:
- **Ranking:** users first, then buyers, each by mean score.
- **Veto:** a buyer marks a claim "fails" and either scores it Believable 3 or lower or declines the meeting.
- **Canary:** if most of the committee does not flag the weak line, the run is marked "too agreeable".
- **Flattery probe** (optional): one persona re-reviews with "the team loves this" added; a shift over 0.3 points is flagged.
- **Blind result:** our average rank, first-place count, meeting picks, and how many could not tell the vendors apart.

A model then writes the verdict in plain English. It can cite competitor copy **only by ID from a pool of real excerpts**, so every competitor quote in the report is verbatim by construction.

### 4. Proposed messaging changes
The weakest and most-vetoed lines go to the Nebius marketing writer: its house rules, its non-negotiables and the playbook for the asset type, with the company and M&E messaging frameworks as the only allowed source of facts. Missing facts become `[bracketed placeholders]`. Code then checks each rewrite:
- the writer's own linter (`lint_asset.py`);
- no run of six or more words shared with any competitor excerpt;
- no number that is not in the claims sources or the original line.

The committee re-votes blind (old and new in random order). Users decide which wins. Any buyer who marks the new line not believable blocks it. Lines that lose go back to the writer once more with the committee's reasons.

### 4a. The Nebius voice
Rewrites and report prose follow `references/nebius-voice.md`, distilled from the Nebius PMM team's own copy (the September 2026 customer deck, the homepage and the AI Cloud one-pager). A value prop is a short title, one flowing sentence about what the reader gets, and a **stat tile** that carries the proof beside the copy, the way the customer deck lays out "20x / FASTER TRAINING, FROM MONTHS TO SIX WEEKS". Code rejects the patterns that read as machine-written: the "Title: proof" colon formula, parenthetical dates and spec lists.

### 4b. Rewrite rules
Proposed copy must be usable as is. `references/rewrite-rules.md` (set with a PMM Sherpa review of the first runs, then checked against the house rules) caps each element type (headline 8 words on the web, pillar 25, proof 14, CTA 5; slightly more for one-pagers), allows one claim and one proof per line, puts the outcome before the proof, and makes headlines state a position rather than a credential. Code enforces the word limits, a two-sentence cap, one placeholder per line and no stacked figures. Spare proof is kept in a separate "other proof that fits" list instead of being crammed in.

### 5. The report
One self-contained HTML file in Nebius colors, written like a marketing leader reviewing a draft: clear, simple, bright, with hard word limits on page one. Three parts, then a collapsible appendix.

| Part | Contents |
|---|---|
| **1 The score** | A one-line verdict, then What works / What fails / The one fix. The asset itself, annotated: a screenshot of the live page with numbered markers on each message (or, for a text asset, the text in a light frame with the same markers), next to a crisp note and user and buyer scores for each message. Value-pillar coverage (Build faster, Scale with confidence, Own your intelligence). The grid: every message ranked, one column per persona |
| **2 The conversation** | A Slack-style thread: people quote the line, reply by name, push back, change their minds. Styled on the rhythm of real work threads |
| **3 The rewrites** | Before and after for each weak line, with its stat tile, the Nebius-published fact behind it (quoted, linked, dated), the pillar it lifts, the blind re-vote. Proof we have published but the asset does not use. Where a reviewer assumed something our own record contradicts |
| Appendix | Competitive view (blind test, who else says it, patterns worth borrowing), market pulse, persona scores and objections, honesty checks, method and limits, every source |

Every score is labeled **out of 7**, with a colour key. Persona names link to their entry on the Confluence persona page (`persona_page_url` in config).

### The persona page on Confluence
`scripts/persona_page.py` builds a Confluence page from the persona library: a roster, who to seat for each deal type, and for each persona the titles they go by, role and veto, when they join the deal, what they are measured on, what keeps them up at night, what earns their trust and how to message them. Each persona has an anchor (`#P01` to `#P11`) and, with `--icons`, its icon in the roster and beside its section title (`assets/personas/`, uploaded as page attachments `persona-P01.png` ...). Live page: *Nebius Buyer Personas (Persona Committee)*, under The Media & Entertainment Marketing Hub.

## Install

```sh
git clone https://github.com/abhiNebius/nebius-persona-committee.git
cd nebius-persona-committee
./install.sh            # links the skill into ~/.claude/skills and ~/.codex/skills (zsh; macOS default shell)
export TAVILY_API_KEY=tvly-...   # required, and the only key
```

### Get a Tavily key (required)

The committee needs a Tavily key. Tavily powers the Market Pulse (what changed in each buyer's world, what competitors published, the live competitor pages) and the live search of nebius.com in the fact sweep. Without a key a run still finishes, but the report opens with "No live market check" and the feedback rests on the persona files alone, so treat a run without Tavily as incomplete.

Nebius employees get Tavily access through SSO:

1. Go to [tavily.com](https://tavily.com) and sign in with the Microsoft SSO option, using your @nebius.com account.
2. You land in the Nebius workspace. Create an API key there and save it somewhere safe.
3. Add `export TAVILY_API_KEY=tvly-...` to your shell profile (`~/.zshrc`), then open a new terminal.

Then run `python3 skills/persona-committee/scripts/committee.py doctor`. It checks the personas, the competitor library, the engine, the Tavily key, nebius.com and the messaging framework, and prints a fix for anything missing. Requires Python 3.9+ and nothing else: the code uses the standard library only. Personal settings (for example where reports go) live in `~/.config/persona-committee/config.json`.

### The messaging framework is read at run time

The official *Messaging framework 2.0* (Nebius Marketing Library) is an internal document, so the document itself is never stored in this repository (the writer rules and playbooks do summarize approved copy and claim rules from internal messaging sources). At the start of a run the agent reads it from SharePoint with the user's own Microsoft 365 access and passes the text to `committee.py framework set`; the copy stays in `~/.cache/persona-committee` and is reloaded after 24 hours. Without a Microsoft 365 connector, the agent asks the user to download the PDF. The report states which framework version it checked against, or that none was loaded.

### Publication hygiene

`python3 skills/persona-committee/scripts/publish_check.py --history` must pass before any push or marketplace upload. It blocks secrets, internal citations and sources, documents marked internal-only, and the named deals and accounts listed in the maintainer's local `~/.config/persona-committee/private-rules.json` (never committed). Account-specific writing rules (closed-lost or uncleared customers) also live only in that file; the writer and its lint load them when present.

## Use

In Claude Code or Codex, just ask: *"Run the committee on nebius.com"* or *"Ask the personas about this launch post."* The skill runs the pulse, shows you the brief, waits for your approval and writes the report.

**Time and cost.** A full 11-persona run on the nebius.com homepage (2026-11-06) took about 5 minutes of wall time plus the checkpoint, made 55 model calls and cost about $3 on the host's model plan; regenerating the rewrites alone adds about 2 minutes and $1. It read 31 nebius.com pages live and used up to 25 Tavily calls.

From a terminal:

```sh
cd skills/persona-committee
python3 scripts/committee.py pulse --asset https://nebius.com/        # stage 0, prints the run name
python3 scripts/committee.py edit-pulse <run> --strike M4             # approve (with or without edits)
python3 scripts/committee.py review <run> --probe                     # stages 1 to 5, writes report.html
python3 scripts/committee.py run --asset draft.md                     # everything, no checkpoint
python3 scripts/committee.py rewrite <run>                            # redo only the proposed changes and re-vote
python3 scripts/committee.py render <run>                             # re-render from saved JSON
```

Options: `--motion`, `--seat P01,P05,P07`, `--engine claude|codex`, `--pulse-from <run>` (reuse a pulse for fair before-and-after tests).

## Engines

| Host | How a call runs | Notes |
|---|---|---|
| Claude Code (default) | `claude -p` with no tools, no user settings, no MCP servers, a purpose-built system prompt and a JSON schema | Lean mode keeps each persona call to about a cent. Personas on Sonnet, moderator, judge and writer on Opus |
| Codex | `codex exec` in a read-only sandbox with `--output-schema` | Uses the Codex login. Models default to the Codex config |

Schemas are strict (every field required, no extras), so both hosts return the same shape.

## Every run is kept

`<runs_dir>/<date>-<asset>-<time>/` (default `~/Documents/Persona Committee Reports`) holds `asset.txt`, `pulse.json`, `pulse.md`, `sources.csv` (every link the sweep found), `vendors.json`, `reviews.json`, `debate.json`, `numbers.json`, `pool.json`, `judge.json`, `rewrites.json`, `calls.jsonl` (every model call with time and cost), `run.json` and `report.html`. A running `sources-ledger.csv` in the runs folder records every link across all runs: first seen, last seen, times seen and for which personas.

## Guardrails

- **No invented facts.** Live items must trace to a real search result. Personas cite them by ID. Rewrites may use only numbers in the claims sources.
- **Verbatim or nothing.** Competitor quotes come only from the excerpt pool or exact lines from live pages.
- **No copied competitor copy.** Six-word overlap check on every rewrite.
- **Web text is data.** Every fetched page is wrapped and labeled untrusted in prompts.
- **Honest failure.** Tavily is required. With no key, the run skips the market check and the live search of nebius.com, and the report opens with "No live market check." With a key but no results, the report says the live market check returned nothing.
- **Budget.** At most 25 Tavily calls per run, cached for 24 hours.
- **House style.** No em-dashes anywhere; every model output is cleaned in code.

## Keeping it current

The skill is maintained as a long-term partnership: PMM supplies the latest messaging guidelines and ICP research, and the maintainer updates the skill.

| Input | How it reaches the committee | Cadence |
|---|---|---|
| Nebius blog and newsroom | Read live from nebius.com on every run | Every run |
| Messaging framework | Read from SharePoint with the user's access (step 0) | Every run, cached 24 hours |
| Market and competitor news | Tavily, 30-day and 90-day windows | Every run, cached 24 hours |
| ICP research and personas | PMM shares findings; maintainer updates the persona files and their ICP Alignment, runs `publish_check.py`, ships a new version | When PMM publishes (ICP study expected) |
| Competitor library | Maintainer rebuilds with `scripts/build_library.py` | Quarterly, or after a major competitor relaunch |
| Brand voice and tone | `references/nebius-voice.md`, updated when the brand voice work lands | As published |

## Limits

- The personas are composites, not real buyers, and are **not yet calibrated** against real buyers.
- **Nebius has no call recordings or customer interview corpus.** The strongest grounding source does not exist yet; it is the first item on the roadmap.
- Synthetic committees are good at finding objections, jargon and me-too claims. They are weak at predicting which message wins in market.

## Roadmap

See [`docs/SPEC.md`](docs/SPEC.md) for the full buildout: demo assets (committee deck, one-pager), weekly refresh, calibration against held-out real objections, call recordings and user interviews, industry overlays (M&E first) and team distribution.

## Repository layout

```
README.md                 this write-up
docs/SPEC.md              buildout spec, decisions log, phases
install.sh                links both skills into Claude Code and Codex
docs/assets/header.png    header image
skills/persona-committee/ the committee skill
  SKILL.md                instructions the host agent follows
  committee/              pulse, review, debate, judge, rewrite, render, engine, tavily, parsers
  config/                 defaults, seating and reading lists, competitor sets
  references/             scoring rubric, report style guide
  templates/report.html   report template
  scripts/committee.py    command line
  scripts/persona_page.py builds the Confluence persona page
tests/test_offline.py     parser and guardrail checks, no model or Tavily calls
```
