---
title: Playbook - Comparison and Migration Pages
asset_types: [12]
created: 2026-09-28
status: draft for approval
evidence_base: 9 entries across 6 companies (Google Cloud 2, Azure 1, OCI 2, Replicate 1, Baseten 1, Together AI 2). No specialist GPU cloud comparison page captured; CoreWeave's paid comparison guide appears only in the cross-cutting file.
---

# Playbook - Comparison and Migration Pages

Scope: "vs" pages, buyer's guides that compare approaches or models, service-mapping pages, and migration or adoption guides. For Nebius this asset type needs the most reframing, because the market's default version is a displacement argument and Nebius is additive.

## 1. Job of this asset

- **Reader:** an architect or ML lead who already runs somewhere else and is deciding whether and where to add a workload; sometimes a champion building an internal case.
- **Stage:** consideration to decision.
- **The one belief:** "I can add Nebius for one workload, compare it fairly on my own data, and keep what already works."
- **The one action:** scope a like-for-like evaluation of one workload.
- **Nebius rename:** for Nebius this asset is an "add a workload" guide or a neutral buyer's guide, not a "switch" page.

## 2. What the market does, by tier

**Hyperscalers (Google Cloud, Azure, OCI). 5 entries.**
- OCI publishes the most head-to-head material: numbered reasons, SKU-to-SKU comparisons, multiples, SLA contrasts, a dated footnote ("All comparisons were performed on June 11, 2024."), and a combative voice ("AWS doesn't...", "holding your data hostage").
- Azure vs AWS is about Microsoft licensing (Windows, SQL) and a commissioned benchmark. It has no AI or GPU comparison at all.
- Google runs the soft version: a neutral service-mapping table (AWS and Azure services mapped to Google equivalents) and migration guides that reframe partial moves as legitimate ("Even if you're not moving everything to Google Cloud, adopting a multicloud approach is still a migration.").
- M&E: OCI's economics and pricing pages name gaming and video; none of the three publishes a GPU or media-model comparison page.

**Inference platforms (Replicate, Baseten, Together). 4 entries.**
- Comparison as buyer's guide: Replicate compares video models on price, resolution, duration, speed and release date with dated data; Baseten ranks open-source image models with "What we love / What to watch out for" and licensing caveats.
- Comparison as measured study: Together's GLM-5.3 vs Claude Fable 5 post has a one-line verdict, methodology, error bars, trial counts and a buyer-native unit ("Per $100 spent, GLM-5.3 solves 17 tasks and Fable solves 3.").
- Migration as a staged playbook: Together's five-stage closed-to-open guide (Discover, Evaluate, Adapt, Decide, Production) that helps the champion sell internally.
- M&E: the buyer's-guide pages are all gen-media (video models, image models). They compare models, not clouds.

**Specialist GPU clouds.** Not captured as pages. The cross-cutting file shows CoreWeave running a paid comparison guide that puts "CoreWeave, hyperscalers, and neoclouds side by side" and leans on "independent ratings". Treat the specialist-cloud pattern as unknown beyond that.

**Evidence is thin** (9 entries, none from a specialist GPU cloud). Lean on Playbook 06 (benchmarks) for measurement rigor and Playbook 04 (case studies) for customer-voiced comparisons.

## 3. The winning skeleton

Two templates. Nebius should use A and B; the classic "Us vs Them" page is deliberately not offered.

**Template A: "Add a workload" guide (modeled on Google's migration guide framing and Together's five-stage playbook)**

| # | Section | Target length | Modeled on |
|---|---|---|---|
| 1 | Headline: the job, not the rival | Under 10 words | Together "Migrating from closed to open source models" (reframed) |
| 2 | Empathy opener plus the partial-move reframe | 40 to 70 words | Google "what if you don't want to migrate all your workloads?" |
| 3 | Which workloads fit (and which stay where they are) | 3 to 6 bullets each side | Framework section 4 "Workload focus" line |
| 4 | Service mapping: what you use today and its Nebius equivalent | Table, 6 to 12 rows | Google AWS/Azure/GCP service comparison table |
| 5 | Staged plan: scope, evaluate, adapt, decide, run | 5 stages, 40 to 80 words each | Together five-stage playbook |
| 6 | How to measure fairly | 4 to 6 rules | Together methodology; Replicate dated-data disclaimer |
| 7 | Packaging the result for stakeholders | 1 paragraph plus a 5-line checklist | Together "communicate the 'why' to stakeholders" |
| 8 | Proof: one customer who added a workload | 1 story card with scope note | Playbook 04 additive stories |
| 9 | CTA | 1 line plus 1 button | Copy Kit CTA |

**Template B: Neutral buyer's guide by approach (modeled on Replicate's video-model comparison and Baseten's pros and cons)**

| # | Section | Target length | Modeled on |
|---|---|---|---|
| 1 | Problem headline | Under 12 words | Replicate "It's hard keeping up with every new video model." |
| 2 | Who this guide is for and what it compares | 2 to 3 sentences | Replicate two-part breakdown promise |
| 3 | Comparison table by approach, not by vendor | 4 to 6 approaches, 5 to 8 criteria, dated | Replicate spec table; Washington Post three-way table (reframed) |
| 4 | Per approach: "Good fit when" and "Watch out for" | 2 to 4 bullets each | Baseten "What we love / What to watch out for" |
| 5 | How Nebius fits, stated once | 40 to 60 words | Framework section 6 comparisons |
| 6 | Methodology and dates | Footnotes | OCI dated footnote; Together "Every figure below comes from this run" |
| 7 | CTA | 1 line plus 1 button | Copy Kit CTA |

**Approaches to compare in Template B (framework section 6 and 4):** hyperscaler AI services; specialist GPU clouds; inference platforms and model APIs; general-purpose clouds; owned GPUs; Nebius as an added workload. Criteria: workload fit (training, batch, serving), control of models and weights, orchestration choice, capacity options, engineering support, deployment and regional requirements.

## 4. Headline and opening formulas

**F1. Buyer's problem, then the promise of help.**
> It's hard keeping up with every new video model. In this post we'll help you pick the best one for your needs.
Replicate, Compare AI video models, https://replicate.com/blog/compare-ai-video-models

**F2. One-line verdict.**
> A statistical tie on the first attempt, and a 5.4x price gap that decides the rest.
Together AI, GLM-5.3 vs. Claude Fable 5 on DeepSWE, https://www.together.ai/blog/glm-5-3-vs-claude-fable-5-on-deepswe-cost-coding-and-routing

**F3. The partial-move reframe.**
> And what if you don't want to migrate all your workloads? Even if you're not moving everything to Google Cloud, adopting a multicloud approach is still a migration.
Google Cloud, Cloud migrations made easy, https://cloud.google.com/blog/products/infrastructure-modernization/aws-to-google-cloud-migration-guides

**F4. Empathy opener.**
> Migrations are the bane of any mature company.
Together AI, Migrating from closed to open source models, https://www.together.ai/blog/migrating-from-closed-to-open-source-models

**F5. Staged-playbook promise.**
> A practical, five-stage playbook for moving from closed models to open source models: discover, evaluate, adapt, decide, and take it to production.
Together AI, Migrating from closed to open source models, https://www.together.ai/blog/migrating-from-closed-to-open-source-models

**F6. Neutral mapping statement.**
> This table lists generally available Google Cloud services and maps them to similar or comparable offerings in Amazon Web Services (AWS) and Microsoft Azure.
Google Cloud, Compare AWS and Azure services to Google Cloud, https://cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison

**F7 (do not use for Nebius). Head-to-head price delta.**
> Oracle Cloud Infrastructure charges 50% less for compute, 70% less for block storage, 80% less for networking
OCI, Cloud Economics, https://www.oracle.com/cloud/economics/

**Nebius headline formulas (drafts for approval, built from approved copy)**
- "Add Nebius for your next model or production workload." (Copy Kit differentiation copy, "Additive cloud entry")
- "Start with one AI workload." (framework section 6 close) as the H1 of a Template A guide.
- Template B H1: [Draft: a buyer's-problem line naming the choice, for example where to train and serve a media model, approved before use.]

## 5. Proof rules

**Hierarchy observed**
1. Your own measured run with methodology, trial counts and error bars (Together GLM vs Fable).
2. Dated, like-for-like SKU comparisons with footnotes (OCI m6a.xlarge; Replicate "correct as of July 7, 2025").
3. Commissioned third-party study (Azure Principled Technologies; OCI ESG). Weaker, because commissioned.
4. Adoption statistics ("More than 95 percent of Fortune 500 companies use Azure"). Weakest for a technical buyer.

**Framing rules**
- Date every number and say where it came from: "Every figure below comes from this run, so it can differ from other public GLM-5.3 vs. Claude Fable 5 scorecards." (Together)
- Use a buyer-native unit: "Per $100 spent" (Together). For M&E: cost per accepted asset or per finished minute, only from a measured run.
- Real data beats benchmarks: "benchmarks are directionally useful, true tests are done with real data." (Together)
- Name licensing and commercial-use caveats: "the [dev] variant is open-weight but requires a separate license for commercial use." (Baseten)

**Credible vs inflated**
- Credible: Together's methodology section and scoreboard; Replicate's dated table.
- Inflated or stale: OCI's June 2024 comparisons still live; Baseten's "updated Feb 27, 2026" on stale content; Azure's "up to 5 times faster while paying up to 93 percent less".

**Nebius proof rules**
- Nebius does not publish its own head-to-head numbers against a named competitor on public pages. The Copy Kit: "For a named competitive asset, establish a specific, current comparison." That comparison must be current, specific to the configuration, dated and cleared; until then, compare approaches.
- ClusterMAX 3.0 is the cleanest independent comparison source. Public copy says "Rated Platinum in SemiAnalysis ClusterMAX 3.0" (or "one of two providers rated Platinum") and links the Nebius blog post. The full provider tier table is for seller and internal battlecard use; do not reproduce it on a public comparison page, and never claim Nebius ranks above CoreWeave.
- Customer proof for Template A should be a story where Nebius added a workload: E6 Wubble (runs with integration into its GCP environment; confirm permission) or E3 Recraft V4 (a hardware-generation move to HGX B200 on Nebius, "with minimal migration code changes"). Recraft V4 is a migration between GPU generations, not between clouds; say so.

## 6. Voice rules

**Do**
- Be neutral and non-combative. Google's mapping table and migration blog are the register.
- Be honest about trade-offs. Together: "Keep the lower-cost model and escalate to Fable only for Rust and serialization work."
- Help the champion. Together: "Once you've proven OSMs can match or surpass the functionality of your current closed source offering, you need to package these results and communicate the "why" to stakeholders."
- State what stays in place. Framework: "Existing clouds, owned GPUs and model APIs can stay in place."

**Don't**
- Don't attack. OCI: "AWS doesn't offer a financially backed performance SLA"; "Instead of holding your data hostage with exorbitant egress fees".
- Don't use "switch", "move off", "replace", "rip", "leave".
- Don't compare on a dimension you cannot source today (cost, uptime, latency, egress).
- Don't let "updated" dates cover stale content.

## 7. CTA patterns

**Observed**
- Free trial: "Try Oracle Cloud Free Tier"; "Start free" (Azure); "$300 in free credits" (Google).
- Content: "Read the Principled Technologies report"; "Estimate your costs"; "Learn how you can save up to 72% in annual costs (PDF)".
- Implicit try: Together's comparison and migration posts end with an implicit "try it on Together".

**Nebius CTA set**
- Template A primary: "Benchmark your game AI or media workload."
- Template A for training programs: "Plan capacity for your next training run."
- Template B for serving decisions: "Evaluate your model-serving deployment."
- Close with Copy Kit closing copy: "Start with one model or production workload. Define the performance, cost and control requirements, then evaluate Nebius against them."

## 8. Excerpt bank

> And what if you don't want to migrate all your workloads? Even if you're not moving everything to Google Cloud, adopting a multicloud approach is still a migration.
Google Cloud, Cloud migrations made easy, https://cloud.google.com/blog/products/infrastructure-modernization/aws-to-google-cloud-migration-guides
Why it works: legitimizes the partial, additive move. The closest competitor line to Nebius's stance.

> a well-executed multicloud strategy lets you maintain flexibility, avoid vendor lock-in, and improve system resilience.
Google Cloud, Cloud migrations made easy, https://cloud.google.com/blog/products/infrastructure-modernization/aws-to-google-cloud-migration-guides
Why it works: frames multicloud as the buyer's strategy, not the vendor's win.

> This table lists generally available Google Cloud services and maps them to similar or comparable offerings in Amazon Web Services (AWS) and Microsoft Azure.
Google Cloud, Compare AWS and Azure services to Google Cloud, https://cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison
Why it works: a comparison that reads as documentation, useful to an architect.

> Times and prices are correct as of July 7, 2025. Video generation speed can improve over time
Replicate, Compare AI video models, https://replicate.com/blog/compare-ai-video-models
Why it works: dates the data and admits it will change.

> Every video model is available for commercial use on Replicate.
Replicate, Compare AI video models, https://replicate.com/blog/compare-ai-video-models
Why it works: answers the commercial-rights question M&E buyers ask first.

> What to watch out for with FLUX.1: ... the [dev] variant is open-weight but requires a separate license for commercial use.
Baseten, The best open-source image generation model, https://www.baseten.co/blog/the-best-open-source-image-generation-model/
Why it works: a licensing caveat builds trust with studios.

> When two models are this close on quality, the price gap becomes the entire decision.
Together AI, GLM-5.3 vs. Claude Fable 5 on DeepSWE, https://www.together.ai/blog/glm-5-3-vs-claude-fable-5-on-deepswe-cost-coding-and-routing
Why it works: tells the reader how to decide, not just what the numbers are.

> Every figure below comes from this run, so it can differ from other public GLM-5.3 vs. Claude Fable 5 scorecards.
Together AI, GLM-5.3 vs. Claude Fable 5 on DeepSWE, https://www.together.ai/blog/glm-5-3-vs-claude-fable-5-on-deepswe-cost-coding-and-routing
Why it works: scopes the claim to the measurement, the discipline Nebius needs.

> benchmarks are directionally useful, true tests are done with real data.
Together AI, Migrating from closed to open source models, https://www.together.ai/blog/migrating-from-closed-to-open-source-models
Why it works: sets up a workload benchmark as the real test, which is Nebius's CTA.

> Once you've proven OSMs can match or surpass the functionality of your current closed source offering, you need to package these results and communicate the "why" to stakeholders.
Together AI, Migrating from closed to open source models, https://www.together.ai/blog/migrating-from-closed-to-open-source-models
Why it works: equips the champion, who is the real reader of a migration guide.

> * All comparisons were performed on June 11, 2024.
OCI, Oracle Cloud vs. AWS, https://www.oracle.com/cloud/oci-vs-aws/
Why it works: the footnote mechanism is right. (The date shows it was never refreshed.)

## 9. Anti-patterns observed

- **Attack voice.** "AWS doesn't offer a financially backed performance SLA" (OCI); "holding your data hostage" (OCI economics). Conflicts with the additive, multi-cloud-by-default stance.
- **Stale comparisons live for two years.** OCI's June 2024 and December 2024 comparisons observed live in September 2026.
- **Asymmetric presentation.** OCI shows its own dollar figure and competitors as multiples.
- **Commissioned studies presented as neutral.** Azure's Principled Technologies report.
- **Comparison on the wrong axis.** Azure vs AWS compares licensing, with no AI or GPU content. A Nebius comparison must be on the workload.
- **"Updated" dates on stale content.** Baseten's image-model guide shows a 2026 update with an old model list.
- **"First" claims.** "We're the first cloud vendor to guarantee performance" (OCI).
- **Competitive-migration stories.** Google's PONOS "migration from AWS to Google Cloud" (games page, Playbook 03). Nebius never publishes a "moved off X" story.
- **Exclusivity by qualifier.** CoreWeave's paid guide leans on "independent ratings" while its site says "Still the only one"; SemiAnalysis rated two providers Platinum.

## 10. Nebius rules for this asset

**Positioning inputs (framework section 6, verbatim)**
| Approach | Their strength | Nebius |
|---|---|---|
| Hyperscalers (AWS, Azure, Google Cloud, OCI) | broad services and existing contracts. | focused AI infrastructure, hands-on engineering and a neutral partner. |
| Specialist GPU clouds (CoreWeave, Lambda, Crusoe, Nscale) | dedicated GPU capacity and AI expertise. | media-model co-engineering and an integrated cloud. Compare results on your workload. |
| Inference platforms (fal, Replicate, Baseten, Together AI) | fast access to model APIs and serving. | training through inference, with control of custom models and runtimes. |
| General-purpose clouds (DigitalOcean, Scaleway, Vultr, OVHcloud) | familiar application services. | infrastructure for more demanding training and model serving. |

Close every comparison with: "Start with one AI workload. Existing clouds, owned GPUs and model APIs can stay in place."

**Rules**
- Public pages compare approaches, not named vendors. Named-competitor comparisons are internal or seller assets (battlecards) and need a current, specific, dated substantiation per the Copy Kit.
- "Their strength" is always stated. It is what makes the Nebius line credible.
- No universal cost, uptime, latency, capacity or egress advantage.
- Neutrality is a stated business fact, narrowly: "without a competing studio or proprietary media-model business." Never "never compete" or claims about how competitors use customer content.
- Scope boundaries are part of the comparison: render farms, CDNs and game-server hosting are separate requirements; partner APIs or on-device inference may remain the production route.
- Service mapping (Template A section 4) uses the Copy Kit product table for the Nebius column. Map to what the buyer runs today: Slurm clusters to Managed Soperator; Kubernetes GPU node pools to Managed Kubernetes; batch containers to Serverless AI Jobs; custom model containers to Serverless AI Endpoints; supported open models to Token Factory; experiment tracking to Managed MLflow; object and shared file storage to Object Storage and Shared Filesystem. Do not name competitor products in public versions unless legal clears it; use generic terms.

**M&E adaptation**
- Model makers: compare where to train, post-train and serve a proprietary media model. The framework's decisive axis is control of custom models and runtimes from training through inference.
- Gaming: compare where a defined game-AI workload runs alongside the game platform. Do not imply the game backend moves.
- Content creation: compare how a media-processing or generation workflow is added with access controls and storage for proprietary assets.

**Illustrative Nebius Template A outline (approved copy or placeholders)**
1. H1: "Start with one AI workload."
2. Opener: [Draft: two sentences on why teams add capacity for a specific model or production workload, built from framework section 1.] Then: "Existing clouds, owned GPUs and model APIs can stay in place."
3. Fits well: training and post-training; batch media processing; model serving (framework "Workload focus"). Stays where it is: traditional render farms, CDNs, game-server hosting.
4. Service mapping table (generic "what you run today" to the Copy Kit product lines).
5. Stages: scope the workload and its requirements; evaluate on real data; adapt with Nebius engineers ("Work with Nebius engineers to resolve the network, data and software issues that slow training or serving."); decide against the defined requirements; run in production.
6. Measure fairly: equivalent quality, accepted output, stated baseline, dated results (Claim Notes: "Measure accepted output at equivalent quality.").
7. Stakeholder pack: [checklist for the champion: requirement, method, result, cost per useful output, control review].
8. Proof: E6 Wubble or E3 Recraft V4 with scope note.
9. CTA: "Benchmark your game AI or media workload." plus the Copy Kit closing copy.

## 11. Skill spec hooks

**Inputs the skill must collect before drafting**
- Template (A add-a-workload guide, or B buyer's guide by approach). Reject requests for a public named "Nebius vs X" page and offer A or B.
- Target audience (model makers, gaming, content) and the workload in scope.
- The buyer's current stack in generic terms, for the mapping table.
- Whether the asset is public or internal (internal battlecards may use the ClusterMAX tier table and named comparisons with substantiation).

**Lint checklist**
- No competitor named in a public version unless an attached, dated substantiation is provided and cleared.
- Every approach row includes "their strength".
- Closing line includes "Existing clouds, owned GPUs and model APIs can stay in place." or the approved additive entry copy.
- No displacement vocabulary: "switch", "move off", "replace", "rip", "leave", "migrate from [cloud]", "fell short", "doesn't offer".
- Every number has a date, a source and a configuration; tables carry "as of" dates.
- No universal cost, uptime, latency, capacity or egress claim.
- ClusterMAX referenced only as "Platinum" or "one of two providers rated Platinum", linked to the Nebius blog; no ranking above CoreWeave; no public tier table.
- Neutrality phrasing matches the narrow approved statement.
- CTA from the Copy Kit set.
- No em-dash (U+2014).
- Review date and refresh owner stated; content older than 6 months flagged for review.
