---
name: persona-committee
description: Run Nebius messaging past a synthetic buying committee of 11 evidence-based buyer personas (users such as Founder-CTO Farah and Inference Engineer Ingrid; buyers such as CFO Clara and CISO Cecil). Reads the official messaging framework (SharePoint, with the user's own access) and what Nebius has published (live from nebius.com) and checks the live market with Tavily first, shows that brief for approval, then scores every message with every persona, runs a blind test against competitor copy and a Slack-style committee thread, and hands weak lines to the Nebius marketing writer for rewrites grounded in published proof, which the committee re-votes. Produces a Nebius-branded HTML report: the score (annotated asset and message grid), the conversation, the rewrites, then an appendix. Use when asked to test, pressure-test, review or get buyer feedback on messaging, a homepage, a landing page, a launch, an ad, a one-pager or any copy; or to "run the committee", "ask the personas" or "what would buyers think".
---

# Persona Committee

A buying committee you can call on any piece of Nebius messaging. It never replaces real buyers. It finds objections, unclear claims and me-too positioning before copy ships.

## What you need

- **Claude Code or Codex**, logged in. Every model call runs through the host's own login.
- **Tavily key** in `TAVILY_API_KEY`. Required, and the only API key. It powers the market check and the live search of nebius.com. Nebius employees get one through SSO: go to tavily.com, sign in with the Microsoft SSO option using the @nebius.com account, create an API key in the Nebius workspace, save it, and export it as `TAVILY_API_KEY` in the shell profile. If the key is missing, tell the user it is required and give them these steps before starting. If they choose to go ahead anyway, the run continues without the market check and the report says "No live market check."
- **Microsoft 365 access** to the Nebius Marketing Library, to read the messaging framework (step 0).
- Everything else ships with the skill: the 11 personas (`data/personas`) and the competitor library (`data/competitors`). Nebius blog posts and press releases are read live from nebius.com on every run; nothing is stored locally.

Check setup at any time: `python3 scripts/committee.py doctor`. It prints a fix for anything missing.

## What leaves this machine

- The asset text goes to the host model (Claude or Codex) under the user's own login.
- Short search queries derived from the asset's topic go to Tavily. Do not run unannounced launches or embargoed copy through the committee without the owner's consent.
- nebius.com pages are read anonymously over HTTPS. The messaging framework is read with the user's own Microsoft 365 access and cached only in `~/.cache/persona-committee`.

## How to run it

All commands run from this skill's folder: `python3 scripts/committee.py ...`

### 0. Load the messaging framework (once a day)
```
python3 scripts/committee.py framework status
```
If `fresh` is false, load it before step 1:
1. Read every page of the framework with the Microsoft 365 connector: `read_resource` on the `sharepoint_uri` that `framework status` prints (pass `startPage` 1 and an `endPage` at or above the page count).
2. Save the text, unchanged, to a scratch `.md` file, then run `python3 scripts/committee.py framework set <file.md>`.
3. With no Microsoft 365 connector: ask the user to open the `share_url`, download the PDF and give you its path. Read the PDF with your own file tools, save the text as `.md`, then run `framework set`.
If the user cannot provide it, continue: the report will say the framework was not loaded. Never commit or share the saved copy; it is an internal document.

### 1. Market Pulse (always first)
```
python3 scripts/committee.py pulse --asset <file | URL | ->
```
- Options: `--motion token_factory_sprint|capacity_deal|enterprise_relay|brand`, `--seat P01,P05,P07` (override the committee), `--engine codex`, `--pulse-from <run>` (reuse an earlier pulse for a fair before-and-after test).
- For pasted copy, save it to a scratch file first, or pipe it with `--asset -`.
- For a PDF, Word or slide file, read it with your own file tools, save the text to a scratch `.md` file, and pass that file. The script reads text, HTML and URLs only.
- If `doctor` or a run reports missing personas, the install is out of date: reinstall from the repository (the personas ship in `data/personas/`). Never invent personas.
- It prints the run name and the path of `pulse.md`.

### 2. Checkpoint: show the brief and wait
Read `pulse.md` and show the user, in a compact form:
- the committee that was seated;
- the claims under review;
- each live item (ID, one-line headline, source and date);
- competitor page changes.

Then ask: approve as is, strike items, or add an item. Do not continue until the user answers. Then run:
```
python3 scripts/committee.py edit-pulse <run> [--strike M3,M5] [--add "headline | url"]
```
Run `edit-pulse` with no options to approve as is. If the user said up front to skip the checkpoint, use `run` instead of `pulse` (it does every stage in one go).

### 3. The committee
```
python3 scripts/committee.py review <run> [--probe]
```
- Takes a few minutes: 11 private reviews in parallel, a debate, the judge, rewrites and a blind re-vote.
- `--probe` adds the flattery test (recommended for important assets).
- It prints the report path, the headline, the canary result and the status of each rewrite.

### 4. Hand over
- Give the user the report path (`report.html` in the run folder) and open it if they ask.
- Summarize in five lines or fewer: the verdict, the top and bottom message in the grid, the two biggest objections, and which rewrites were recommended or blocked. Mention any correction where a reviewer assumed something Nebius's published record contradicts.
- If the canary failed, say so first: the run was too agreeable and its praise should be discounted.

## Rules

- Never skip the checkpoint unless the user asked to.
- Never edit persona files or the competitor library from this skill. They change only through the maintainer's update process (`scripts/build_personas.py`, `scripts/build_library.py`), with approval.
- The report is internal. Never publish, send or upload it without the user's explicit approval.
- Rewrites with `[bracketed placeholders]` need sourced facts before anything ships.
- State the limits when presenting results: synthetic personas, not calibrated against real buyers, and no call recordings or customer interviews behind them yet.

## What is inside

| Folder | Contents |
|---|---|
| `committee/` | The pipeline: pulse, review, debate, judge, rewrite, render, plus the engine (Claude Code or Codex) and Tavily client |
| `config/` | Defaults, persona seating and reading lists, competitor sets, the messaging framework location |
| `data/` | The 11 personas (with their ICP alignment) and the competitor excerpt library, scrubbed for publication |
| `references/` | Scoring rubric and report style guide |
| `templates/` | The HTML report template |
| `scripts/committee.py` | The command line, including `doctor` and `framework` |
| `scripts/publish_check.py` | Maintainer check for secrets, internal sources and named deals; run before every commit |
