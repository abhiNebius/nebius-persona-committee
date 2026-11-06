# Nebius Marketing House Rules (company-wide)

Loaded for every rewrite, before the asset-type playbook. Distilled from the Marketing Asset Library analysis (309 competitor excerpts, 2026-09-28). The official Messaging framework (loaded at run time) wins on claims and positioning; these rules win on form and voice. Media and entertainment assets also load `house-rules-me.md`.

## 1. Where claims come from

- **Positioning, pillars and proof:** the official Messaging framework 2.0, read from SharePoint at the start of each run, plus the facts the Nebius fact sweep verified on nebius.com for this run.
- **Customer proof:** only customer stories the framework or nebius.com publishes, with their stated baseline (for example Basecamp Research, Rhoda, Revolut in the framework).
- Nothing in the Marketing Asset Library is a source for a Nebius claim. Competitor quotes are for study only and are never reused as Nebius copy.
- Target accounts are never shown as customers. Uncleared customer results stay out of public copy.
- If a needed fact is missing, write a bracketed placeholder: `[metric from published customer story]`. Never invent a metric, customer, quote, price or date.

## 2. Standing claim rules

- **ClusterMAX 3.0:** "Nebius is rated Platinum in SemiAnalysis ClusterMAX 3.0 (September 2026)." Say what the test measured. Never "only", "one of the only", or a ranking above CoreWeave. Link `nebius.com/blog/posts/nebius-platinum-clustermax-3-0`, never the paywalled article. "ClusterMAX Gold" is stale everywhere.
- **Protection:** match to documented controls, services and regions. No absolute safety, automatic compliance or unqualified residency.
- **Comparisons:** tied to their reported baseline and dated. No universal cost, uptime, latency, capacity or egress advantage.
- **"First", "only", "largest", "fastest":** only with a linked partner or third-party source and an "as of" date.

## 3. Additive, made concrete

Nebius is added alongside existing clouds, owned GPUs and model APIs. Never rip-and-replace. Do not merely say "additive" (every competitor now does). Fill the template:

> **We add [workload] when [condition], measured by [metric against the customer's baseline, from a published story].**

Conditions buyers name: a training run exceeds contracted capacity; a launch or viral spike needs same-day serving; a new model starts greenfield; a production queue peaks around a schedule.

Closing copy (approved): "Start with one model or production workload. Define the performance, cost and control requirements, then evaluate Nebius against them."

**Banned displacement language:** "chose us over", "switched from", "migrated away", "replace your cloud", "rip and replace", "hyperscalers fell short", "GPUs retired", "hyperscalers cannot".

## 4. Proof hierarchy (use the highest tier available)

1. Named customer + one number against their own baseline + the mechanism.
2. Buyer voice in public (quote in a story, release, panel or post). Secure it before writing.
3. Independent rating or verified benchmark, with the method explained (ClusterMAX Platinum, verified MLPerf).
4. Honesty devices: "what we learned", a limit, a dated comparison.
5. NVIDIA partnership facts, stated plainly, never the main proof.
6. Scale and capacity facts, only with a source.

Every number carries **unit, baseline, date, and source**. In drafts, tag each with `[src: <story or note>]` or a Markdown footnote `[^n]`. The lint script checks this.

**Never:** "up to" without a baseline; unnamed-competitor charts; vendor-borrowed multipliers; numbers that differ from our other assets.

## 6. Voice

**Do**
- Open on the reader's workload or moment, not on Nebius.
- Result in the first sentence of any case study, benchmark or launch.
- Specific nouns and verbs: train, adapt, serve, batch, queue, asset, weights, run.
- Promise in the headline, proof directly beneath it.
- Short sentences for emphasis. Vary length.

**Do not**
- Clichés: purpose-built, at scale, pilot to production, experimentation to production, unlock, supercharge, next-generation, cutting-edge, seamless, game-changing, revolutionize, leverage, best-in-class, world-class, unmatched, unparalleled, industry-leading.
- Coined terms not already in the framework (competitors live on "goodput", "AI superfactory", "Frontier Firm"; we do not).
- Leading with table stakes: "full-stack", "vertically integrated", "no egress fees", uptime and SOC 2 rows.
- Slang or emoji.
- Childlike simplification. Clear is not simplistic.

**Punctuation.** No em-dashes, ever. Colon to explain, period to land a point, comma for rhythm, parentheses for an aside.
- Before: "The era of AI experimentation is over -- production-grade execution is here."
- After: "The era of AI experimentation is over. Production is here."

## 8. Headline formulas

| Formula | Use |
|---|---|
| Plain three-beat | "Build faster. Scale with confidence. Own your intelligence." |
| Named customer + one number | "[Customer] [verb] [cleared metric vs baseline] on Nebius" |
| Workload + promise | "The AI-native cloud for production AI." (framework one-liner) |
| Reader's question | "What does your next training run need?" (validate before use) |
| Avoid: qualifier game | Not "Still the only one." Use "Platinum-rated in SemiAnalysis ClusterMAX 3.0." |

## 10. Competitor facts safe to use internally

These inform framing. Do not attack competitors by name in external copy.
- CoreWeave markets ClusterMAX as "Three-time Platinum. Still the only one." and never names the second Platinum provider.
- fal named AWS its preferred cloud provider (May 2026).
- NVIDIA's IBC and NAB 2026 M&E co-marketing names only AWS.
- Crusoe uses "burst capacity" language close to ours; our difference is training through inference plus co-engineering.
