---
title: Playbook - Third-Party Validation
asset_types: [18]
created: 2026-09-28
status: draft for approval
evidence_base: 13 type-18 entries across 7 companies (CoreWeave, Crusoe, AWS, Google Cloud, Azure, OCI, Replicate), plus validation usage seen inside type-04 and type-06 assets (Baseten Speechify and fal H3 Max on Artificial Analysis; Azure GB300 with Signal65) and the SemiAnalysis ClusterMAX 3.0 digest in the Knowledge Hub
---

# Playbook - Third-Party Validation

## 1. Job of this asset

A third-party validation asset (rating announcement blog, evergreen rating page, analyst-badge post, commissioned-study landing page, and the short "independently recognized" proof line reused everywhere else) is read by technical evaluators who want someone other than the vendor to vouch for the cluster, and by executives and procurement who need a defensible reason on paper. It sits at consideration to decision and is recycled into ads, decks, battlecards and email for the life of the rating. It must make the reader believe that an independent party tested the thing that matters to them, and that the result is current. The rating is evidence, never the message: it has to be translated into what it means for the buyer's workload.

## 2. What the market does, by tier

**Specialist GPU clouds (CoreWeave, Crusoe)**
- CoreWeave turns ClusterMAX into a standing campaign: a rating blog, a site-wide banner ("Three-time Platinum. Still the only one."), an evergreen /semianalysis page with an analyst video, and a question headline ("Is your AI infrastructure Platinum-rated?"). Its structure is strong: explain the test, quote the analyst, map the test to five customer benefits, then show operational receipts. Its framing is the one Nebius must not copy: "only", streak-as-superiority, and a veiled jab at peers ("unlike providers who hand over hardware they cannot fully operate").
- CoreWeave also pairs a modest Gartner placement (Visionary) with a stronger line from a separate Gartner research note, and uses an Artificial Analysis bar chart to compare against named rivals without saying "vs." in its own voice.
- Crusoe explains the NVIDIA Exemplar Cloud program before claiming it, and pre-empts the cherry-pick objection ("not a single benchmark on a favorable workload"). It bundles clean energy into the validation claim.
- Evidence note: the evergreen CoreWeave /semianalysis page was still on the 2.0 "twice" message when observed. Freshness is a real failure mode.

**Inference platforms (Replicate, Baseten, fal)**
- Artificial Analysis is the shared currency for the inference tier. Replicate prints Artificial Analysis ELO tables; Baseten cites Speechify's model rank on the Artificial Analysis leaderboard inside a case study; fal cites Artificial Analysis and Design Arena rankings for H3 Max.
- They validate the model or the serving result, not the cluster. Evidence here is thinner (1 type-18 entry, plus usage inside type-04 and type-06).

**Hyperscalers (AWS, Google Cloud, Azure, OCI)**
- Gartner Magic Quadrant is the hyperscaler validator. Each post picks the axis it wins and names it precisely (AWS "highest on the Ability to Execute axis"; Google "furthest for completeness of vision"), leans on tenure ("16th consecutive year", "eighth consecutive year", "third consecutive year"), quotes Gartner's own definitions, uses compliant hedges ("In our opinion"), offers the report, and closes with the Gartner disclaimer.
- The badge is a springboard into a product pitch (AWS pivots to AWS Transform; OCI to distributed cloud).
- Microsoft uses a commissioned Forrester Total Economic Impact study as a hero CTA on its M&E page, discloses "commissioned by Microsoft", and teased it months ahead at IBC.
- Azure uses Signal65 as a third-party observer quoted in a benchmark post (see Playbook 06). The pool does not record Signal65's commercial relationship to Microsoft; treat any observer as potentially commissioned until disclosed.

**M&E-specific versions**
- Microsoft's commissioned Forrester TEI is the only vertical-specific (M&E) third-party study in the set.
- No competitor ties an infrastructure rating to a media workload. That is open ground: explain what the rating's tests mean for video-model training, diffusion serving or production batch jobs.

## 3. The winning skeleton

Two formats. The rating announcement (blog or press release) and the evergreen rating page. Both reuse a one-line proof statement.

**A. Rating announcement blog** (700 to 1,200 words)
1. **Headline** (8 to 14 words): rater, rating, tier, date. No exclusivity. Modeled on OCI ("Oracle Recognized as a Leader in the 2025 Gartner Magic Quadrant...") and Crusoe Exemplar.
2. **Lede** (1 to 2 sentences): the rating plus scope (what was tested, on which hardware). Modeled on Crusoe ("running 8 frontier models across 13 precision configurations on 512 NVIDIA Blackwell Ultra GPUs").
3. **The analyst's own sentence** (1 quote), attributed by name and publication. Modeled on CoreWeave's Dylan Patel pull-quote and Nebius's own "The verdict in their own words?" opener.
4. **What the rater is and how it tests** (100 to 180 words): scale of study, categories, test phases. Explain the badge before you claim it. Modeled on CoreWeave "ClusterMAX 3.0 raised the bar" and Crusoe "What Exemplar is".
5. **Findings mapped to buyer benefits** (3 to 5 blocks, 60 to 120 words each): each block = what was tested, the analyst's quote on it, what it means for the workload. Modeled on CoreWeave "What Platinum means for customers" and Nebius's own "Break a node. See what happens."
6. **An honest finding** (60 to 120 words): something the tester found and the provider fixed. Modeled on Nebius's "Stress the storage. Find the problem. Fix it. Test again."
7. **What this means for [audience]** (80 to 150 words): the translation into a specific workload.
8. **Report access** (1 line): free link or free image, never gated text. Modeled on OCI "A complimentary copy of the report is available here."
9. **Disclaimer / attribution line** (1 to 2 lines). Modeled on OCI's Gartner disclaimer.
10. **CTA** (1 primary).

**B. Evergreen rating page** (400 to 700 words), modeled on CoreWeave /semianalysis
1. Headline plus current rating and date.
2. What the rating system is (2 to 3 sentences).
3. Analyst conversation video or quote.
4. Criteria list with the findings under each.
5. Link to the full announcement and any free report asset.
6. CTA.
7. A "last updated" stamp and an owner, so it never goes stale.

**C. The one-line proof statement** (for ads, decks, email footers, case-study sidebars): `[Rater] [program], [date]: [tier or result], [scope qualifier].` Modeled on Crusoe's "Independently recognized:" stacking line (noted in the group patterns).

## 4. Headline and opening formulas

**F1. Badge plus tenure** (hyperscaler standard)
> For the 16th consecutive year, Gartner has recognized Amazon Web Services (AWS) as a Leader ... and once again placed AWS highest on the Ability to Execute axis.

AWS, https://aws.amazon.com/blogs/migration-and-modernization/aws-named-a-leader-in-gartners-2026-strategic-cloud-platform-services-magic-quadrant-16-years-running/

**F2. Pick the dimension you win and name it precisely**
> For the eighth consecutive year, Gartner has named Google a Leader in the Gartner Magic Quadrant for Strategic Cloud Platform Services. This year, however, marks a major milestone: Google is now positioned furthest for completeness of vision.

Google Cloud, https://cloud.google.com/blog/products/compute/google-is-a-leader-in-gartner-magic-quadrant-for-scps

**F3. Claim with full scope in one sentence**
> Crusoe Cloud has earned NVIDIA Exemplar Cloud validation for large-scale AI training on NVIDIA HGX B300, running 8 frontier models across 13 precision configurations on 512 NVIDIA Blackwell Ultra GPUs, powered entirely by geothermal energy in Iceland.

Crusoe, https://www.crusoe.ai/resources/blog/crusoe-earns-nvidia-exemplar-cloud-validation-on-blackwell-ultra

**F4. Explain the test, then the result**
> SemiAnalysis reviewed 77 providers within a market landscape spanning 323 providers, incorporated feedback from more than 200 end users, and updated its criteria across 10 categories.

CoreWeave, https://www.coreweave.com/blog/coreweave-becomes-the-only-provider-to-earn-three-consecutive-platinum-clustermax-tm-ratings

**F5. Pre-empt the cherry-pick objection**
> This breadth matters, showing it is not a single benchmark on a favorable workload.

Crusoe, https://www.crusoe.ai/resources/blog/crusoe-earns-nvidia-exemplar-cloud-validation-on-blackwell-ultra

**F6. Third party's chart does the comparing**
> Across 11 inference providers evaluated on the current top open-source model, CoreWeave simultaneously delivered the highest output speed at the most cost-efficient performance level measured.

CoreWeave, https://www.coreweave.com/news/coreweave-achieves-1-ranking-for-inference-speed-and-price-performance-for-moonshot-ais-kimi-k2-6-model-in-independent-benchmark

**F7. Report-access opener**
> For the third consecutive year, Oracle has been named a Leader in the Gartner® Magic Quadrant™ for Strategic Cloud Platform Services. A complimentary copy of the report is available here.

OCI, https://www.oracle.com/news/announcement/oracle-recognized-as-a-leader-in-the-2025-gartner-magic-quadrant-for-strategic-cloud-platform-services-2025-08-08/

**F8. Question headline for the evergreen page** (use with care)
> Is your AI infrastructure Platinum-rated?

CoreWeave, https://www.coreweave.com/semianalysis

## 5. Proof rules

**Validator map (who validates what)**

| Validator | What it validates | Who uses it in the set | How Nebius uses it |
|---|---|---|---|
| SemiAnalysis ClusterMAX | GPU cloud cluster quality: audit, performance, reliability, hands-on | CoreWeave (campaign), Nebius | Primary infrastructure validator. Nebius is Platinum in 3.0 (Sep 2026), one of two. |
| NVIDIA Exemplar Cloud | Training performance against NVIDIA reference recipes | Crusoe | Nebius has published Exemplar posts (GB300 for training, 2026-04-29; H200, 2025-09-29). Quote them exactly from the Nebius post. |
| MLPerf (MLCommons) | Benchmark results, verified or open division | CoreWeave, Lambda, OCI, Azure | See Playbook 06. |
| Artificial Analysis | Inference-tier results: model quality ELO, provider speed and price | Replicate, Baseten (Speechify), fal (H3 Max), CoreWeave (Kimi K2.6) | Token Factory and inference results only, when Nebius places. Cite date and model every time. |
| Gartner MQ / Critical Capabilities | Enterprise vendor position | AWS, Google, OCI, CoreWeave | Only if Nebius is placed. [Nebius Gartner placement: not in the M&E evidence register; do not claim.] |
| Commissioned studies (Forrester TEI, SemiAnalysis TCO, Signal65, Principled Technologies, ESG) | Economic impact or performance, paid for by the vendor | Microsoft (Forrester TEI), Azure (Signal65 as observer), Nebius (SemiAnalysis TCO) | Always labelled "commissioned by Nebius". |

**Hierarchy (strongest first)**
1. Independent, hands-on rating with published methodology and the analyst's own sentence (ClusterMAX with quotes).
2. Vendor-independent validation program with breadth disclosed (NVIDIA Exemplar across models and precisions; verified MLPerf).
3. Independent leaderboard with date and scope (Artificial Analysis).
4. Analyst positioning (Gartner MQ) with axis named and disclaimer.
5. Commissioned study, explicitly labelled.
6. Borrowed or adjacent analyst quotes pulled from a different report than the badge (CoreWeave pairing "Visionary" with a "company to beat" research note). Legitimate only when both sources are cited.

**How to cite**
- Always name the rater, program, version or edition, and date: "SemiAnalysis ClusterMAX 3.0, September 2026".
- Quote the analyst verbatim and attribute. Never paraphrase an analyst into a stronger claim.
- State scope: what was tested (hardware, cluster size, workloads). ClusterMAX 3.0 tested a 32-GPU Blackwell cluster per provider (GB300 NVL72 or HGX B300 in Nebius's case).
- State the field honestly: "one of two providers rated Platinum", "77 providers reviewed hands-on".
- Commissioned studies carry the label in the same sentence as the finding, not in a footnote only. Model: "a Forrester Consulting New Technology Total Economic Impact study, commissioned by Microsoft, December 2025." The Nebius SemiAnalysis TCO study describes itself as "This independent report, commissioned by Nebius".
- Use compliant hedges where the rater requires them (Google: "In our opinion"; OCI: "Gartner does not endorse any vendor, product or service depicted in its research publications").
- Link to the free source only. The ClusterMAX article is paywalled; link nebius.com/blog/posts/nebius-platinum-clustermax-3-0 or the free podium image.
- Date-stamp every rating reference. Retire stale tiers everywhere at once (Nebius "ClusterMAX Gold" claims are now out of date).

**Credible vs inflated**
- Credible: explaining the methodology, including a problem the tester found; naming the tier table's size; quoting the analyst's words, not your own summary.
- Inflated: "only", "#1 AI Cloud" when the rater has a shared top tier (CoreWeave "CoreWeave Ranks as #1 AI Cloud - again" on the /semianalysis page); streaks framed as superiority over a peer in the same tier; inconsistent proof numbers across pages (CoreWeave "9/10 of the top foundation model providers" vs "eight of the leading 10"); dateline typos (CoreWeave's Kimi K2.6 release dated "May 11, 2025").

## 6. Voice rules

**Do**
- Let the analyst speak first. "The verdict in their own words?" is the Nebius opener pattern (nebius.com Platinum post).
- Explain the test before the claim. "The NVIDIA Exemplar Cloud initiative sets a transparent benchmarking standard for cloud providers." (Crusoe).
- Translate into a buyer outcome. "it is an objective, NVIDIA-validated signal that training jobs will run efficiently and predictably on Crusoe, with no guesswork required." (Crusoe).
- Pair each principle with a customer quote (Google MQ AI Application Development Platforms: "principle, then customer quote").
- Use multicloud reassurance where it helps. "Meeting customers where they are, even when that means operating across multiple providers, is not a concession. It is a commitment to solving the real problem." (AWS). It is external validation for the additive stance.

**Don't**
- Don't claim exclusivity. "Three-time Platinum. Still the only one." (CoreWeave).
- Don't jab at peers. "unlike providers who hand over hardware they cannot fully operate" (CoreWeave).
- Don't inflate a shared tier into rank. "CoreWeave Ranks as #1 AI Cloud - again" (CoreWeave).
- Don't let an adjective carry the analyst's weight ("unmatched operating system", CoreWeave).

## 7. CTA patterns

**Observed**
- Report access: "Download the full 2026 Gartner Magic Quadrant" (AWS); "A complimentary copy of the report is available here." (OCI); "Read the full report" (CoreWeave Gartner).
- Webinar with the analyst: "Watch now" (CoreWeave ClusterMAX blog).
- Hero study CTA: "Get the TEI study" (Microsoft M&E).
- Trial before commit: "NVIDIA HGX B300 is available on Crusoe Cloud now, with trial runs before you commit" (Crusoe Exemplar).
- Evergreen: "Ready to get started? Experience the Platinum platform." / "Connect with us" (CoreWeave /semianalysis).

**Nebius CTA set (Copy Kit section 8)**
- ClusterMAX and Exemplar posts (reliability, training): **Plan capacity for your next training run.**
- Artificial Analysis or inference validation: **Evaluate your model-serving deployment.**
- Any validation post aimed at M&E: **Benchmark your game AI or media workload.**
- Closing copy (approved): "Start with one model or production workload. Define the performance, cost and control requirements, then evaluate Nebius against them."
- Secondary: link to nebius.com/blog/posts/nebius-platinum-clustermax-3-0.

## 8. Excerpt bank

> Only two providers earned Platinum and CoreWeave is the only cloud provider to achieve Platinum in all three major ClusterMAX evaluations

CoreWeave, ClusterMAX 3.0 blog, https://www.coreweave.com/blog/coreweave-becomes-the-only-provider-to-earn-three-consecutive-platinum-clustermax-tm-ratings
Why it matters: it concedes the fact Nebius relies on (two Platinum providers), then narrows to "all three" to manufacture exclusivity. Study the move; never copy it.

> SemiAnalysis reviewed 77 providers within a market landscape spanning 323 providers, incorporated feedback from more than 200 end users, and updated its criteria across 10 categories.

CoreWeave, same asset, same URL
Why it works: study scale makes the rating's weight legible. The same facts are safe for Nebius to cite (digest "Study scale").

> Maximized GPU utilization ... Accelerated time to production ... Predictable performance at scale ... Lower operational burden ... Future-proof continuity

CoreWeave, same asset, same URL
Why it works: five buyer benefits translated from the rating. The structure to borrow.

> This breadth matters, showing it is not a single benchmark on a favorable workload.

Crusoe, NVIDIA Exemplar Cloud validation on Blackwell Ultra, https://www.crusoe.ai/resources/blog/crusoe-earns-nvidia-exemplar-cloud-validation-on-blackwell-ultra
Why it works: pre-empts the cherry-pick objection in one sentence.

> The NVIDIA Exemplar Cloud initiative sets a transparent benchmarking standard for cloud providers.

Crusoe, same asset, same URL
Why it works: explains the badge before claiming it.

> Amazon Web Services (AWS) is the longest-running Leader in this Magic Quadrant.

AWS, Gartner MQ SCPS 2026, https://aws.amazon.com/blogs/migration-and-modernization/aws-named-a-leader-in-gartners-2026-strategic-cloud-platform-services-magic-quadrant-16-years-running/
Why it works: a precise, verifiable superlative scoped to one report. Precision is what makes it safe.

> In this update, Google is a Leader, positioned highest in Ability to Execute and ranked #1 ranking across the three use cases assessed in the associated Critical Capabilities report.

Google Cloud, Gartner MQ AI Application Development Platforms, https://cloud.google.com/blog/products/ai-machine-learning/google-named-a-leader-in-the-gartner-magic-quadrant
Why it works: stacks the MQ with the companion Critical Capabilities report and names the exact dimension.

> Gartner does not endorse any vendor, product or service depicted in its research publications

OCI, Gartner MQ SCPS 2025, https://www.oracle.com/news/announcement/oracle-recognized-as-a-leader-in-the-2025-gartner-magic-quadrant-for-strategic-cloud-platform-services-2025-08-08/
Why it works: the compliant disclaimer. Every rater has an equivalent; include it.

> New Technology: The Projected Total Economic Impact™ Of Microsoft's AI Solutions For Media And Entertainment Organizations is a Forrester Consulting New Technology Total Economic Impact study, commissioned by Microsoft, December 2025.

Microsoft, M&E page footnote, https://www.microsoft.com/en-us/ai/media-entertainment
Why it works: the labelling model for any commissioned study (who ran it, who paid, when, and that it is "Projected").

> ELO ratings are from Artificial Analysis.

Replicate, AI video is having its Stable Diffusion moment, https://replicate.com/blog/ai-video-is-having-its-stable-diffusion-moment
Why it works: a one-line source citation under a table. The inference-tier habit.

> Its SIMBA 3.0 model is a top-10 TTS model globally on Artificial Analysis' leaderboard for quality

Baseten, Speechify case study, https://www.baseten.co/resources/customers/speechify-real-time-text-to-speech/
Why it works: third-party validation of the customer's model inside a case study makes the vendor part of a quality story.

> H3 Max generates a 5-second video in under 3 seconds. In our human preference evaluations against twelve leading video models, it ranks first on quality, prompt understanding, and aesthetics. Independent benchmarks from Artificial Analysis and Design Arena rank it first as well.

fal, H3 Max: built with fal inference and training, https://blog.fal.ai/h3-max-built-with-fal-inference-and-training/
Why it works: in-house eval first, then independent leaderboards to corroborate it.

> Meeting customers where they are, even when that means operating across multiple providers, is not a concession. It is a commitment to solving the real problem.

AWS, Gartner MQ SCPS 2026, same URL as above
Why it matters: a hyperscaler validating multi-provider reality. Useful context for Nebius's additive stance.

## 9. Anti-patterns observed

- **"Only" framing on a shared tier.** "Three-time Platinum. Still the only one." (CoreWeave). ClusterMAX 3.0 has two Platinum providers. Nebius never says "only" and never frames Platinum as a win over CoreWeave.
- **Shared tier rewritten as rank.** "CoreWeave Ranks as #1 AI Cloud - again" (CoreWeave /semianalysis).
- **Veiled jabs.** "unlike providers who hand over hardware they cannot fully operate" (CoreWeave).
- **Stale rating pages.** CoreWeave's /semianalysis page still carried the 2.0 "twice" message after 3.0 published. Nebius's equivalent risk: any live "ClusterMAX Gold" line.
- **Borrowed-note upgrade.** CoreWeave pairs its "Visionary" MQ placement with "the company to beat" from a different Gartner note. Legitimate only with both sources cited; never blur them.
- **Inconsistent proof numbers.** "9/10 of the top foundation model providers run on CoreWeave" vs "eight of the leading 10" (CoreWeave).
- **Dateline and hygiene errors.** CoreWeave's Kimi K2.6 release (published May 2026) carries "May 11, 2025".
- **Unlabelled or footnote-only commissioning.** Signal65 appears as a "third-party observer" in the Azure benchmark post; the pool does not capture any sponsorship disclosure. Nebius labels commissioned work in-line.
- **Rating as the whole message.** Badge posts that pivot straight into an unrelated product pitch (AWS to AWS Transform). The rating must be translated into the buyer's workload first.

## 10. Nebius rules for this asset

**ClusterMAX 3.0 (the primary validator)**
- Claim plainly: "Nebius is rated Platinum in SemiAnalysis ClusterMAX 3.0 (September 2026), the top tier, one of two providers globally." Never "only", never "#1", never "above CoreWeave". The digest is explicit: "Do not claim Nebius is rated above CoreWeave. The accurate claim is 'one of only two providers rated Platinum.'"
- Safe to say: Nebius moved up from Gold (ClusterMAX 2.0) to Platinum (ClusterMAX 3.0). The digest also notes Nebius was the one provider to move up into Platinum this round; keep that as seller context and phrase it as "moved up to Platinum", so the "only" rule and its lint stay clean.
- Lead analyst quote (the one Nebius quotes publicly): "Nebius is unquestionably an industry leader with strong offerings in every category."
- Findings safe to quote externally with attribution (digest "What SemiAnalysis found"):
  - Reliability: "A good cluster is generally boring. On Nebius, burn-ins run without errors; Slurm is topology-aware; the packages we need are on the cluster and generally recent; WAN is good; the orchestration layers are free of footguns."
  - Soperator: "Nebius's approach makes this stress-free for the operator."
  - Recovery: "The fact that this process is self-driving counts in Nebius's favor."
  - Storage: "It proved sturdy and fast... per-client, it outperformed the median, and we could further verify that it scaled to handle demanding workloads across two racks."
  - Observability: "an excellent suite of dashboards shedding light on, among other things, cluster health."
  - Peer framing: along with CoreWeave, Nebius "serves as a measuring stick for others in the industry."
- Study scale safe to cite: 77 providers reviewed hands-on; 323 tracked; more than 200 end users interviewed; 19 providers earned any Medallion.
- Link externally to nebius.com/blog/posts/nebius-platinum-clustermax-3-0 (or the free podium image). Never link or excerpt the paywalled article text beyond attributed quotes.
- **Internal-only, never in copy** (digest "Guardrails"): premium-pricing and "seller's prices" observations, the capacity-auction anecdote and prepayment terms; the "Russian accents" line; the GB300 node return-to-service duration (detection was immediate and automatic, which is the point to make); construction and permitting delays at Béthune and Vineland; "They still trail CoreWeave on many technical aspects and relationships with both NVIDIA and the frontier labs."
- Competitor tiers (Gold: Google Cloud, Oracle; Silver: Lambda, Azure; Bronze: AWS, Together, Crusoe, DigitalOcean; Not Recommended: Nscale, OVHCloud; Participation Ribbon: Vultr) belong in battlecards and seller enablement, not in public M&E copy. The framework rule is "Compare results on your workload."
- The proposed evidence-register entry for ClusterMAX 3.0 in the digest needs the maintainer's approval before the framework is edited. Until then, cite the digest and the Nebius blog as sources.

**Mapping ClusterMAX to M&E (the translation competitors do not do)**
- Burn-ins, fault injection and auto-return to service map to **Scale with confidence** and the value block **High-performance training with fewer disruptions** (long video-model and image-model training runs).
- The storage retune under concurrent load maps to **Engineering for the model's bottlenecks**. The digest notes storage matters disproportionately for media training.
- "They are the most active of all neoclouds in the short-term cluster market" (digest) supports **Capacity that fits the workload** and the additive, burst stance. It is a business-context statement: cite with care.
- Pair with a customer story: Recraft V4 (E3: "fault detection and checkpoint recovery") or Recraft (E2) turns the rating into a lived result.

**Other validators**
- NVIDIA Exemplar: quote Nebius's own Exemplar posts exactly (GB300 for training, 2026-04-29; H200, 2025-09-29). Borrow Crusoe's "explain the program first" structure. Not in the M&E evidence register: flag for approval.
- Artificial Analysis: use only for Token Factory or inference results where Nebius or a Nebius partner places, with model, metric, date and a link. Never generalize a single model's placement to "fastest inference".
- Gartner, Forrester, IDC: [no Nebius placement in the M&E evidence register]. Do not reference.
- Commissioned studies: the SemiAnalysis TCO study is labelled "commissioned by Nebius" in the same sentence every time. It describes Nebius as "a gold-tier neocloud", which was accurate for ClusterMAX 2.0; add "now rated Platinum in ClusterMAX 3.0" when quoting it (digest "Stale claims"). Its pricing inputs are a February 2026 snapshot; state the date.

**Guardrails from the Copy Kit and framework**
- Use the study as evidence, never as the message. Positioning comes from the framework (category, proposition, three pillars).
- No universal cost, uptime, latency, capacity or egress advantage (Copy Kit section 9).
- Additive: validation supports "add Nebius for your next model or production workload", never "switch".
- Update every live "ClusterMAX Gold" reference to Platinum in one pass (digest lists the M&E Solution Page Overhaul brief, the physical AI page badge, the 2026-09-09 guidance note, Technical Story v2 and the Closed-Won dossier).

**Illustrative Nebius outline: "What ClusterMAX Platinum means for media-model training"**
- **H1:** Nebius is rated Platinum in SemiAnalysis ClusterMAX 3.0
- **Lede:** SemiAnalysis rated Nebius Platinum in ClusterMAX 3.0, published 23 September 2026, after hands-on testing of NVIDIA GB300 NVL72 and HGX B300 clusters. Nebius is one of two providers rated Platinum.
- **Analyst's sentence:** "Nebius is unquestionably an industry leader with strong offerings in every category."
- **How ClusterMAX tests:** 77 providers reviewed hands-on, 323 tracked, more than 200 end users interviewed. Audit, performance and reliability phases, including 8-hour burn-ins and destructive fault injection.
- **Finding 1, reliability:** [burn-in quote] + what it means for long media-model training runs: Health checks, node recovery and observability help keep workloads progressing. (Copy Kit, Scale with confidence)
- **Finding 2, recovery:** "The fact that this process is self-driving counts in Nebius's favor." + [M&E translation, no duration]
- **Finding 3, storage:** [storage quote] + [translation for media datasets and checkpoints]
- **Honest finding:** the storage issue SemiAnalysis found at 128+ ranks, the retune, the re-test.
- **Customer proof:** Recraft moved training and inference workloads to HGX B200 with minimal migration code changes and hands-on engineering support. (E3)
- **What this means for M&E:** Start with one AI workload. Existing clouds, owned GPUs and model APIs can stay in place. (framework section 6)
- **Source line:** SemiAnalysis ClusterMAX 3.0, September 2026. Summary: nebius.com/blog/posts/nebius-platinum-clustermax-3-0
- **CTA:** Plan capacity for your next training run.

## 11. Skill spec hooks

**Inputs the future skill must collect before drafting**
- Validator, program, edition and publication date.
- Nebius's result or tier, and the field (how many providers, how many at that tier).
- The approved quote list and the internal-only list for that validator (for ClusterMAX 3.0, the digest's Guardrails section).
- Scope of testing (hardware, cluster size, workloads).
- Commissioning status (independent, vendor program, commissioned by Nebius) and the required disclaimer wording.
- Free public link to cite.
- Target M&E audience and the workload to translate the rating into.
- Paired customer story (evidence register ID).
- Any stale claims to retire (for example, "ClusterMAX Gold").
- Approval status for any validator not yet in the evidence register.

**Lint checklist**
- Rater, program, edition and date appear together in the first 50 words.
- No "only", "#1", "sole", "unmatched", "leader over" or any wording implying Nebius ranks above CoreWeave on ClusterMAX.
- ClusterMAX claims include "one of two" or equivalent field context.
- No text from the digest's internal-only list (pricing premium, seller's prices, capacity auction, prepayments, Russian accents, return-to-service duration, site delays, "trail CoreWeave").
- Every analyst quote matches the approved list character for character and is attributed to SemiAnalysis (or the relevant rater).
- External link points to nebius.com/blog/posts/nebius-platinum-clustermax-3-0 or a free asset; no link into the paywalled article.
- No "ClusterMAX Gold" anywhere, except in a clearly dated historical reference.
- Commissioned studies carry "commissioned by Nebius" in the same sentence as the finding.
- Gartner, Forrester or IDC references fail unless an approved Nebius placement exists.
- Artificial Analysis citations include model, metric and date.
- At least one finding is translated into an M&E workload outcome.
- No competitor tier table in public copy.
- CTA from the Copy Kit section 8 set.
- No em-dash (U+2014) anywhere.
