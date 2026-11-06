---
title: Playbook - Pricing Pages
asset_types: [11]
created: 2026-09-28
status: draft for approval
evidence_base: 10 entries across 10 companies (AWS, Google Cloud, OCI, fal, Replicate, Baseten, Together AI, CoreWeave, Lambda, Crusoe). Pricing FAQ fragments also appear in type 02 (DigitalOcean GPU Droplets, OVHcloud Cloud GPU, Lambda 1-Click Clusters).
---

# Playbook - Pricing Pages

Scope: public pricing pages and pricing sections on product pages, plus pricing explainers used in M&E campaigns. This playbook governs structure, framing and language. It never supplies Nebius prices: every number comes from the live Nebius pricing source on the day of drafting.

## 1. Job of this asset

- **Reader:** the AI Builder comparing options (per-GPU-hour, per-output, commitment terms), and finance or procurement checking predictability.
- **Stage:** decision. Also a consideration-stage trust signal: a clear public page tells a developer-led buyer that the vendor is easy to start with.
- **The one belief:** "I can see what this will cost for my workload, the terms are predictable, and there is a path from trying to committing."
- **The one action:** start on public rates, or ask for a capacity plan for a larger or longer commitment.

## 2. What the market does, by tier

**Specialist GPU clouds (CoreWeave, Lambda, Crusoe). 3 entries, plus product-page pricing in type 02.**
- Public per-GPU-hour list prices are the norm for developer-led buyers (Lambda "NVIDIA H100 SXM ... $3.99"; Crusoe "NVIDIA H100 80GB HGX $3.90/GPU-hr").
- CoreWeave prices per 8-GPU or rack instance ("NVIDIA HGX H100 ... On-Demand Price: $49.24 / Hour"), which reads high next to per-GPU competitors.
- Flagship SKUs are gated behind sales at CoreWeave (GB300/B300) and Crusoe (Blackwell, MI355X).
- Commitment language is softened: Crusoe "Growth-aligned commitments"; CoreWeave "up to 60% discounts over our On-Demand prices for committed usage"; Lambda "Contact us for reserved capacity at our lowest prices."
- Transfer fees are a trust anchor: CoreWeave "no ingress, egress, or transfer fees"; Lambda "no ingress/egress fees".

**Inference platforms (fal, Replicate, Baseten, Together). 4 entries.**
- Pricing in creative output units: per second of video, per image, per megapixel, per audio minute (fal, Replicate, Together).
- fal adds an "Output per $1" column and normalization footnotes ("normalized to 1MP").
- A plain-English explanation of billing modes (Replicate: "Some models are billed by hardware and time, others by input and output.").
- One-sentence growth path (Together: "Most teams start with serverless inference and move to dedicated endpoints at scale.").
- Tiered plans with enterprise features (Baseten: "Use existing cloud commitments", "Full control over data residency").

**Hyperscalers (AWS, Google Cloud, OCI). 3 entries.**
- Reference-doc register. Google hides GPU list prices behind sub-pages and a calculator; discount programs dominate (Spot up to 91%, CUDs).
- AWS Capacity Blocks show the per-accelerator rate in parentheses next to the instance rate, and state that reservation prices move with supply and demand.
- OCI sells price as the story: "Simple and competitive, by default", competitor multiples, a dated table, a bill-comparison offer. Its egress copy names gaming and video explicitly.

**M&E-specific versions:** pricing in creative output units (fal, Replicate, Together) is the M&E-native move. OCI ties egress pricing to games and video streaming. No one prices by production-schedule capacity windows, which is where M&E burst demand actually sits.

**Evidence is moderate** (10 entries). Enough for structure and units; not enough to judge which layout converts.

## 3. The winning skeleton

| # | Section | Target length | Modeled on |
|---|---|---|---|
| 1 | Hero: one-line pricing principle plus two CTAs | H1 under 8 words; principle 15 to 25 words | Lambda "AI cloud pricing / Clear, straightforward pricing..."; Replicate one-line principle |
| 2 | How billing works | 3 to 5 bullets, one per billing mode | Replicate billing-mode explanation |
| 3 | Rate tables by product, per-GPU-hour first | One table per product family; unit in every column header; per-GPU rate in parentheses where the instance is multi-GPU | Lambda tables; AWS Capacity Blocks parenthetical |
| 4 | Capacity options, one buying rule each | 3 to 4 rows: option, best for, term | CoreWeave Capacity Plans; Lambda product ladder |
| 5 | Growth path | 1 sentence | Together "Most teams start with serverless inference..." |
| 6 | What is included and what is billed separately | 4 to 8 lines | CoreWeave storage and SUNK lines; OCI "You don't pay extra for..." |
| 7 | Worked example | 1 example, 3 to 6 lines of arithmetic | AWS Capacity Blocks worked billing example |
| 8 | Workload cost framing (optional, M&E) | 1 block, only with measured data | fal "Output per $1" |
| 9 | FAQ | 5 to 8 questions | DigitalOcean GPU Droplets pricing FAQ |
| 10 | Commitment CTA band | 1 line plus 1 button | Lambda "Contact us for reserved capacity"; OCI "Request a bill comparison" |

**Section notes**
- **Rate tables.** Unit on every number: "$/GPU-hour", "$/second of allocated resource", "$/1M tokens". Put the date the table was last updated above it.
- **Capacity options.** One line each: what it is for, not a feature list. CoreWeave's four lines are the template.
- **Included vs billed.** State storage-class and transfer terms exactly as product and legal confirm them. Do not generalize.
- **Worked example.** Pick a realistic M&E job shape (for example a batch processing job on Serverless AI Jobs, or a multi-week training reservation) and show the arithmetic with today's rates.
- **Workload cost framing.** fal's "output per $1" is the right idea for creative buyers, but Nebius may use it only with a measured, cleared customer or internal benchmark and the configuration stated.

## 4. Headline and opening formulas

**F1. Category plus plain adjective.**
> AI cloud pricing
> Clear, straightforward pricing for Instances, 1-Click Clusters™, and Superclusters.
Lambda, Lambda pricing page, https://lambda.ai/pricing

**F2. Principle statement.**
> You only pay for what you use on Replicate. Some models are billed by hardware and time, others by input and output.
Replicate, Replicate pricing, https://replicate.com/pricing

**F3. Three-adjective promise.**
> Fast, reliable, and cost-efficient.
fal, fal pricing, https://fal.ai/pricing

**F4. By-default claim.**
> Simple and competitive, by default
OCI, OCI Pricing, https://www.oracle.com/cloud/pricing/

**F5. Wordplay with a real promise inside.**
> Production inference that won't break your product or your bank.
Baseten, Pricing built for growth, https://www.baseten.co/pricing/

**F6. Value triplet.**
> Built for value, scalability & speed
Crusoe, Crusoe Cloud pricing, https://www.crusoe.ai/cloud/pricing

**F7. Reservation purpose statement.**
> With Amazon EC2 Capacity Blocks for ML, you can reserve just the amount of accelerator capacity you need to run your machine learning workloads.
AWS, Amazon EC2 Capacity Blocks for ML pricing, https://aws.amazon.com/ec2/capacityblocks/pricing/

**Nebius formulas**
- F1 or F2 shape. [Draft for approval: H1 "Pricing" plus one principle sentence built from approved copy, for example "Choose compute and storage around useful output at the required quality." from the Copy Kit value block "Control over workload economics".]
- M&E pricing section headline, approved: "Control over workload economics."

## 5. Proof rules

**What counts as proof on a pricing page**
1. The price itself, public, per unit, dated. Lambda: "The pricing does the persuading."
2. A worked example with arithmetic (AWS).
3. Normalization footnotes that explain comparisons (fal: "For a fair comparison, we've normalized these values to show approximate output per $1.").
4. Explicit inclusions (CoreWeave "SUNK Free*"; OCI "You don't pay extra for...").
5. Competitor price multiples (OCI table showing "$340 | 13X | 10X | 10X"). Weakest and riskiest; not for Nebius.

**Framing rules**
- Every table carries an "as of" date. OCI's "pricing as of December 5, 2024" live in September 2026 is the cautionary case.
- Show list and committed pricing honestly. fal's "List Price" vs "As low as" gap invites negotiation and reads as a bait price.
- Keep the unit consistent with the market norm for the buyer: per GPU-hour for compute buyers, per output for managed inference.
- Discount ceilings ("up to 60%") need the conditions stated beside them.

**Credible vs inflated**
- Credible: "Reservation prices are updated regularly based on trends in supply and demand for EC2 Capacity Blocks." (AWS; honest about mechanism)
- Credible: "Video models are billed by output unit -- per second or per video -- depending on the model." (fal)
- Inflated: "It's cost-effective scalability at its best." (fal)
- Inflated: showing your own price in dollars and competitors only as multiples (OCI), which makes the gap look bigger than a like-for-like table would.

## 6. Voice rules

**Do**
- Plain, tabular, short. Lambda and Replicate write almost nothing and let the numbers work.
- Explain each billing mode in one sentence. Replicate: "Most models are billed by the time they take to run."
- Name the growth path once. Together: "Most teams start with serverless inference and move to dedicated endpoints at scale."
- Soften commitment language without hiding it. Crusoe: "Avoid GPU lock-ins with tailored agreements that scale with your needs and budget."

**Don't**
- Don't editorialize about competitors ("holding your data hostage", OCI economics page).
- Don't write "lowest", "cheapest", "best price".
- Don't gate the answer to "how much" behind a form for standard SKUs.
- Don't hide the unit (CoreWeave's per-instance figure next to per-GPU market norms confuses comparison).

## 7. CTA patterns

**Observed**
- Self-serve: "Start Building" (fal), "Get started" (Baseten, Crusoe), "Launch GPU instance" (Lambda).
- Commitment: "Contact us for reserved capacity at our lowest prices." (Lambda); "Get a quote" (Baseten); "Contact sales" for flagship SKUs (CoreWeave, Crusoe).
- Estimation: "Estimate your costs"; "Request a bill comparison" (OCI); "Pricing calculator" (Google).

**Nebius CTA set**
- Commitment band: "Plan capacity for your next training run."
- Managed inference and Endpoints sections: "Evaluate your model-serving deployment."
- M&E campaign pricing explainer: "Benchmark your game AI or media workload." (turns price into cost per useful output on the buyer's own workload)
- Self-serve: [current console CTA label, confirmed with web].
- Avoid "Request a bill comparison" as a Nebius CTA: it frames Nebius as a replacement for the current bill. A scoped benchmark on one workload is the additive equivalent.

## 8. Excerpt bank

> Reservation prices are updated regularly based on trends in supply and demand for EC2 Capacity Blocks.
AWS, Amazon EC2 Capacity Blocks for ML pricing, https://aws.amazon.com/ec2/capacityblocks/pricing/
Why it works: honest about how the price moves. Also a seller talking point on predictability, if Nebius terms support it.

> p5.48xlarge ... $41.528 USD ($5.191 USD) ... 8 x H100
AWS, Amazon EC2 Capacity Blocks for ML pricing, https://aws.amazon.com/ec2/capacityblocks/pricing/
Why it works: the per-accelerator rate in parentheses lets buyers compare with per-GPU list prices.

> You only pay for what you use on Replicate. Some models are billed by hardware and time, others by input and output.
Replicate, Replicate pricing, https://replicate.com/pricing
Why it works: the whole billing model in two sentences.

> Unlike public models, most private models ... run on dedicated hardware so you don't have to share a queue with anyone else.
Replicate, Replicate pricing, https://replicate.com/pricing
Why it works: explains why dedicated costs more in the buyer's terms (no shared queue).

> Image models are billed by either image count or output size in megapixels (MP). All pricing here is normalized to 1MP to allow simple comparison.
fal, fal pricing, https://fal.ai/pricing
Why it works: a normalization rule stated up front makes the table trustworthy.

> \* For a fair comparison, we've normalized these values to show approximate output per $1.
fal, fal pricing, https://fal.ai/pricing
Why it works: converts price into creative output, the unit an M&E buyer budgets in.

> Most teams start with serverless inference and move to dedicated endpoints at scale.
Together AI, Together pricing, https://www.together.ai/pricing
Why it works: a one-sentence growth path that reduces the fear of choosing wrong.

> Use existing cloud commitments
Baseten, Pricing built for growth, https://www.baseten.co/pricing/
Why it works: an additive, multi-cloud-friendly enterprise line.

> With no ingress, egress, or transfer fees, customers gain the freedom to move data as their workloads demand, without worrying about hidden costs or vendor lock-in.
CoreWeave, CoreWeave pricing page, https://www.coreweave.com/pricing
Why it works: ties a fee policy to the buyer's freedom. (Nebius must not make an egress claim without confirmed terms.)

> Contact us for reserved capacity at our lowest prices.
Lambda, Lambda pricing page, https://lambda.ai/pricing
Why it works: one clear line on how commitment pricing works.

> Pay by the hour for maximum agility and unthrottled compute, or contact us to lock in guaranteed resources at our lowest rates.
Crusoe, Crusoe Cloud pricing, https://www.crusoe.ai/cloud/pricing
Why it works: the two paths, flexibility or commitment, in one sentence.

> OCI customers run web conferences, operate distribution networks, host online games, stream high-quality video, and provide virtual desktops
OCI, OCI Pricing, https://www.oracle.com/cloud/pricing/
Why it works: names M&E workloads on the pricing page so media buyers see themselves.

## 9. Anti-patterns observed

- **Stale comparison tables live for years.** OCI pricing "as of December 5, 2024" and a comparison table still live in September 2026.
- **Asymmetric comparison.** OCI shows its own dollar figure and competitors only as multiples ("$340 | 13X | 10X | 10X").
- **Bait pricing.** fal's "List Price" vs "As low as" columns (H100 "$4.50/h" vs "$1.89/h"); the homepage quotes only the low figure.
- **Gated flagship prices.** CoreWeave and Crusoe send GB300/B300/Blackwell to "Contact sales" while listing older SKUs publicly. Acceptable if said plainly; confusing if the table looks complete.
- **Unit mismatch.** CoreWeave per-instance pricing reads as more expensive than per-GPU competitors.
- **Price maze.** Google keeps GPU list prices off the main pricing page, behind sub-pages and a calculator.
- **Blanket discount ceilings.** "up to 60% discounts" with no conditions beside it.
- **Salesy filler.** "It's cost-effective scalability at its best." (fal)

## 10. Nebius rules for this asset

**What the skill may and may not write**
- May: structure, section copy, billing-mode explanations, capacity-option lines, FAQ questions, worked examples using prices pulled live on the day.
- May not: any price, discount, inclusion or fee claim that is not confirmed from the current Nebius pricing source and product. Use placeholders: [current $/GPU-hour for SKU, as of date].

**Billing and product-scope rules (Copy Kit and Claim Notes)**
- Serverless AI Jobs: "Jobs release resources when complete; per-second billing for allocated resources."
- Serverless AI Endpoints: active Endpoints consume allocated resources. Never "scale to zero", never "billed only on requests".
- Token Factory: pricing is model-specific. List only models in the confirmed catalog.
- Egress and transfer: no universal egress claim. Do not write "free egress", "no egress fees" or "zero egress". State terms per storage class exactly as product confirms. The Overhaul brief v1 line "network ingress and egress at near-zero cost" needs product and legal confirmation under the current guardrails before reuse.
- No "lowest TCO", "cheapest" or hyperscaler price comparisons. The Copy Kit bars universal cost advantages.
- Commitments: no blanket "no commitment" promise (Claim Notes on gaming timing and cost mandates).

**M&E adaptation**
- M&E buyers budget in outputs: an accepted asset, a moderated session, a finished minute of content (Copy Kit value block "Control over workload economics"). A pricing section on the M&E hub or a campaign page should frame cost that way and route to a workload benchmark, not claim a cost per output.
- Burst demand is the M&E pattern (launches, release windows, live events). Present capacity options as a buying rule per demand shape, using approved copy: "Plan reserved capacity for sustained workloads and evaluate on-demand resources for changing requirements."
- Evidence: pricing pages rarely carry customer proof. If one is used, E5 Krisp (training speed vs its A100 baseline) and E1 Higgsfield (first run in under an hour) speak to cost of time, with scope notes. No customer cost-savings figure is approved in the Copy Kit.

**Illustrative Nebius M&E pricing section (approved copy or placeholders only)**
```
H2: Control over workload economics.
Body: Choose compute and storage around useful output at the required quality: a moderated session, accepted asset or finished minute of content. Run batch workloads as jobs and track consumption across your deployment.
Capacity rows:
  Sustained training programs | Plan reserved capacity for sustained workloads. | [term options, confirmed]
  Changing or event-driven demand | Evaluate on-demand resources for changing requirements. | [current on-demand availability]
  Batch media processing | Run containerized batch workloads without operating a cluster. | Per-second billing for allocated resources.
  Managed inference for supported models | Serve supported models without operating the serving stack. | [per-token rates for confirmed models]
Rate table: [SKU | $/GPU-hour | as of date], sourced live.
Included vs billed: [confirmed list from product and legal].
CTA: Plan capacity for your next training run.
Secondary: Benchmark your game AI or media workload.
```

## 11. Skill spec hooks

**Inputs the skill must collect before drafting**
- Live Nebius price list export (SKU, unit, region, date) and the URL it came from.
- Confirmed billing behavior per product (Jobs, Endpoints, Token Factory, storage classes, transfer).
- Commitment options and how they are described publicly.
- Which SKUs are public vs sales-gated.
- For M&E pages: the job shape to use in the worked example, and whether any measured cost-per-output data is cleared.

**Lint checklist**
- Every price has a unit and an "as of" date; every table has a date header.
- No price, discount or fee appears without a matching row in the input price export.
- Multi-GPU instance prices show the per-GPU rate beside them.
- No "free egress", "no egress", "zero egress", "near-zero" (unless confirmed wording is supplied as input), "lowest", "cheapest", "best price", "scale to zero", "no commitment".
- No competitor prices or multiples.
- Every discount statement names its conditions.
- Endpoints are never described as request-only billing.
- CTA labels come from the Copy Kit set or the confirmed console label; no "bill comparison" CTA.
- No em-dash (U+2014).
- Any cost-per-output figure cites a cleared measurement with configuration and date, or is removed.
