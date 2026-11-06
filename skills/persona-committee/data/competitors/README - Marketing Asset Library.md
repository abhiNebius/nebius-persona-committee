---
title: README - Marketing Asset Library
created: 2026-09-28
status: draft for approval
---

# Marketing Asset Library

A reference library of how AI-infrastructure competitors and hyperscalers market themselves. It is meant to become the rulebook behind every future Nebius marketing artefact. It governs **form, structure and voice**. **Positioning and claims** still come from [[CURRENT Nebius M&E Messaging Framework - Refined 2026-09-09]] and [[CURRENT Nebius M&E External Copy Kit]].

Built 2026-09-28 from 309 verbatim-excerpt entries across 15 companies: CoreWeave, Lambda, Crusoe, Nscale, DigitalOcean, Vultr, OVHcloud, fal, Replicate, Baseten, Together AI, AWS, Google Cloud, Azure and OCI.

## Start here

- [[Article - Three Dialects and an Empty Lane]]: the team-facing article (Word render in `Documents/Nebius Artefacts/Three Dialects and an Empty Lane.docx`).
- **Writer skill:** `~/.claude/skills/nebius-marketing-writer/` (SKILL.md, `references/house-rules.md`, `scripts/lint_asset.py`). One writer for every asset type; loads the matching playbook below.
- [[00 Analysis - How AI Infrastructure Markets Itself (Sept 2026)]]: the thesis, the three market dialects, the M&E white space, the proof hierarchy, voice rules, CTAs and the proposed skill architecture.

## Asset Type Playbooks (skill-facing)

Each playbook has 11 sections: job, market by tier, skeleton, headline formulas, proof rules, voice rules, CTAs, excerpt bank, anti-patterns, Nebius rules and a lint checklist.

| # | Playbook | Evidence depth |
|---|---|---|
| 01 | [[Playbook 01 - Homepage and Hero]] | Medium (no hyperscaler homepages) |
| 02 | [[Playbook 02 - Product and Solution Pages]] | Deep |
| 03 | [[Playbook 03 - Industry and Vertical Pages (M&E)]] | Deep. **Drives the M&E solution page** |
| 04 | [[Playbook 04 - Customer Case Studies]] | Deep |
| 05 | [[Playbook 05 - Launch and Announcement Blogs]] | Deep |
| 06 | [[Playbook 06 - Benchmark and Performance Posts]] | Medium |
| 07 | [[Playbook 07 - Technical Deep-Dives and Docs-as-Marketing]] | Medium |
| 08 | [[Playbook 08 - Whitepapers, Ebooks and Reports]] | Medium (gated content seen at landing-page level) |
| 09 | [[Playbook 09 - Events and Conferences]] | Deep |
| 10 | [[Playbook 10 - Press Releases]] | Deep |
| 11 | [[Playbook 11 - Pricing Pages]] | Medium |
| 12 | [[Playbook 12 - Comparison and Migration Pages]] | Thin |
| 14 | [[Playbook 14 - Paid Ads]] | Medium (LinkedIn and Google; Meta empty) |
| 15 | [[Playbook 15 - Social Posts]] | Medium |
| 16 | [[Playbook 16 - Email and Newsletters]] | Thin (3 entries, borrows from adjacent types) |
| 17 | [[Playbook 17 - Partner and Co-Marketing]] | Medium |
| 18 | [[Playbook 18 - Third-Party Validation]] | Medium |
| 19 | [[Playbook 19 - Program Pages]] | Thin |

(Type 13, docs-as-marketing, is folded into Playbook 07.)

## Excerpts by Competitor (raw evidence)

- [[Excerpts - Specialist GPU Clouds A (CoreWeave, Lambda)]]: 54 entries
- [[Excerpts - Specialist GPU Clouds B and General Clouds (Crusoe, Nscale, DigitalOcean, Vultr, OVHcloud)]]: 47 entries
- [[Excerpts - Inference Platforms (fal, Replicate, Baseten, Together AI)]]: 58 entries
- [[Excerpts - Hyperscalers A (AWS, Google Cloud)]]: 53 entries
- [[Excerpts - Hyperscalers B (Azure, OCI)]]: 45 entries
- [[Excerpts - Cross-cutting Touches (Paid, Social, Email, Events, Partner)]]: 52 entries

## Rules for using this library

- Competitor quotes are verbatim, for study only. Never reuse competitor copy in Nebius assets.
- Every Nebius number comes from the framework's customer stories (section 7) or claim notes. Nothing in this library is a source for a Nebius claim.
- ClusterMAX 3.0: "Platinum-rated", never "only".
- Refresh: re-gather every six months, or when a competitor rebrands or relaunches its site.

## Open decisions (before skills are built)

1. **Evidence IDs.** The current framework cites customers by name. E1 to E16 exist only in the archived register (E1 to E8 are M&E; E9 to E16 were removed as non-M&E). The playbooks use archived E1 to E8 as shorthand in places. Decide whether to restore IDs to the framework or cite by name everywhere.
2. **ClusterMAX register entry.** The digest's proposed evidence entry awaits approval.
3. **M&E Solution Page Overhaul brief v1** conflicts with the current Copy Kit (old H1, five pillars, "near-zero cost" egress, ClusterMAX Gold, target accounts in the logo row). Playbook 03 has the reconciliation table.
4. **CTA labels.** Playbooks allow platform button labels ("Book a meeting", "Watch now") with an approved Copy Kit CTA as the purpose line.
5. **Proposals needing an owner:** NVIDIA M&E co-marketing pitch and MDF ask, a named evaluation program (ARENA pattern), booth demo product choice.
