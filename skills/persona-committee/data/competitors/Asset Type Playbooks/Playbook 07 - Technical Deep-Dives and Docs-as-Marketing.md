---
title: Playbook - Technical Deep-Dives and Docs-as-Marketing
asset_types: [7, 13]
created: 2026-09-28
status: draft for approval
evidence_base: 18 entries across 9 companies (type 7, 14 entries: AWS, Google Cloud, Microsoft Azure, CoreWeave, Lambda, Crusoe, Nscale, fal; type 13, 4 entries: Replicate, Lambda), plus adjacent entries for replication steps (Azure benchmark, type 6), the agent-readable page manifest (Lambda homepage, type 1) and open-source manifests (Crusoe MLPerf ad, type 14)
---

# Playbook - Technical Deep-Dives and Docs-as-Marketing

## 1. Job of this asset

A technical deep-dive shows an engineer exactly how a hard workload was made to work, with numbers and method, so the reader trusts the team behind the infrastructure. Readers are AI builders, research leads and pipeline leads at consideration and developer-adoption stages; the post is also forwarded to their leaders as evidence. It must make the reader believe: "these people understand my model's bottlenecks, and I could reproduce this." Docs-as-marketing (cookbooks, prompt guides, quickstarts, changelogs, benchmark hubs, agent-readable pages) does the same job at lower cost and higher frequency, and increasingly for coding agents as well as people.

Sub-types:
- **A. Customer co-authored engineering story** (Lambda SPREEAI, Google Lightricks, Amazon Science Reactor).
- **B. Production pipeline story with an honest recap** (Crusoe Monks x Boomtown, fal clay-to-real short).
- **C. Engineering POV** (CoreWeave platform vs rental, Lambda build and buy, Nscale full-stack latency, Nscale self-healing fleet).
- **D. Reference architecture or pattern** (Azure Orchestrated Media Intelligence, AWS Agentic Arcade, Azure AI superfactory).
- **E. Research post** (Lambda EdiVal-Agent).
- **F. Docs-as-marketing**: cookbook or prompt guide (Replicate), changelog and agent skills (Replicate), benchmark hub (Lambda), replication recipe (Azure), agent-readable page manifest (Lambda).

## 2. What the market does, by tier

**Specialist GPU clouds**
- Lambda writes the best M&E-adjacent deep-dive in the set: SPREEAI virtual try-on (23 min read) opens on the shopper, lets the customer's engineers speak, and shows infrastructure only where it matters (1.7x latency). It also publishes peer-reviewed research on image-editing evaluation (ICLR 2026) and an open benchmark hub with code.
- Crusoe's Monks x Boomtown post is the template for a content-production story: number-led headline, "By the numbers" and "Before vs. after" tables, cost per asset, GPU-hours, and a section on what failed.
- CoreWeave uses the blog for exec and investor POV ("Hardware gets a company into the AI market. Only a platform keeps it there.") and older M&E thought leadership on creative-labor anxiety, with no proof.
- Nscale writes short, contrast-led engineering essays ("users don't experience compute. They experience time.") first as a LinkedIn newsletter, often with no measured metric.

**Inference platforms**
- fal's clay-to-real short is the only studio-craft pipeline post in the set: phases, iteration counts, open-sourced LoRA, and an "honest recap" ("this is not magic, it's a method").
- Replicate owns docs-as-marketing for creators: prompt guides with full prompts and outputs ("Here's what we found"), and a changelog that ships agent skills with install commands and stated limitations.

**Hyperscalers**
- Amazon Science co-authors with the customer (Reactor) and reports before/after kernel timings in milliseconds for real-time video generation. This is the most direct competitive asset for M&E real-time generation.
- Google files a customer-bylined gen-media training post (Lightricks, JAX on TPU) under its Media & Entertainment blog category, with unusual engineering metrics (PRs merged per week).
- Microsoft pairs an exec blog with a technical companion (Orchestrated Media Intelligence) and writes architect-to-architect design principles; GPUs appear in a single clause.
- Azure's benchmark post (type 6) ends with "How to replicate the results" step by step, which turns a claim into a docs asset.

**What M&E-specific versions look like:** end-user moment openings (a shopper, a festival-goer, a player), creative-workflow vocabulary ("A 3D blockout owns the geometry"), cost per asset and turnaround tables, explicit handling of "AI replaces artists" anxiety (CoreWeave), and human-approval rules for creative intent and rights (Microsoft).

## 3. The winning skeleton

**Skeleton 1: customer or pipeline deep-dive (sub-types A and B).** Target 1,800 to 3,500 words.

1. **Headline** (6 to 14 words). Number-led result or the end-user outcome. Modeled on Crusoe "10,195 AI clips in one weekend" and Lambda "How SPREEAI trains the model behind photorealistic virtual try-on."
2. **Summary** (1 paragraph, 40 to 70 words). What was built, for whom, and the result. Modeled on Crusoe and fal italic summaries.
3. **End-user moment** (50 to 120 words). Open on the person using the product, not the GPU. Modeled on Lambda SPREEAI ("A shopper uploads one photo.").
4. **What the model has to get right** (3 to 5 named hard problems, 150 to 350 words). The reader's own problem list. Modeled on SPREEAI (pose, cloth, identity, texture) and Amazon Science (dynamic shapes, memory access, cache).
5. **The result up front** (1 to 3 sentences). Modeled on Crusoe "The result:".
6. **Why this infrastructure** (80 to 150 words, with one customer quote). Modeled on Crusoe "Why Crusoe, why Iceland".
7. **Setup** (spec list, 5 to 10 lines). GPUs, node count, orchestration, storage, models, software versions. Modeled on Crusoe's infrastructure spec list and Azure's config table.
8. **Method in phases** (2 to 5 phases, 150 to 300 words each). Modeled on fal "Phase 0 to 4" and Crusoe Pipeline A / Pipeline B.
9. **By the numbers** (table, 4 to 8 rows) and **Before vs after** (table, 3 to 5 rows, with baseline column). Modeled on Crusoe.
10. **What did not work** (80 to 200 words). Failures, edge cases, what you would change. Modeled on Crusoe ("under 1%") and fal ("Honest recap").
11. **Replicate it** (numbered steps, repo, config, 5 to 10 steps). Modeled on Azure "How to replicate the results" and Crusoe's open-source manifests ("none of it has to be taken on faith").
12. **Customer close** (1 quote, forward-looking). Modeled on Amazon Science ("every pixel will be generated in real time").
13. **CTA** (one sentence, a question to the builder plus a link). Modeled on Crusoe ("Building a generative video pipeline of your own?").

**Skeleton 2: engineering POV (sub-type C).** Target 700 to 1,400 words.
1. Two-sentence contrast opener. Modeled on Nscale "Hardware faults are unavoidable ... How much they cost is not."
2. The reframe (one line). Modeled on Lambda "It's not 'build or buy.' It's 'build and buy.'"
3. The mechanism explained in plain terms, with one sourced threshold or number. Modeled on Nscale TTFT perception thresholds (with a linked HCI source).
4. Conceded counterpoint. Modeled on Lambda "None of this is a knock on frontier models."
5. What it means for the reader's workload (3 bullets).
6. CTA to a sizing or evaluation conversation.

**Skeleton 3: cookbook or prompt guide (sub-type F).** Target 600 to 1,500 words.
1. One-line hands-on hook. Modeled on Replicate "We spent a bunch of time throwing prompts at it. Here's what we found."
2. 3 to 6 capability sections, each with the full input (prompt, config or code) and the output.
3. Limitations, stated plainly. Modeled on Replicate changelog.
4. Run-it CTA with the exact command or endpoint.

**Skeleton 4: changelog or quickstart entry (sub-type F).** 80 to 250 words per entry: date, what shipped, install or run command, how it works, limitations.

**Agent-readable layer (all sub-types).** Lambda's homepage carries a "Lambda Agent Terminal" widget exposing a JSON manifest of the page for AI agents ("page_type," "primary_cta," "intent": "conversion"). Replicate publishes agent skills ("npx skills add replicate/skills"). Coding assistants are now a reader. For each deep-dive or doc, the skill should also emit a short machine-readable summary: page type, workload, hardware, key result with source, replication link, primary CTA.

## 4. Headline and opening formulas

1. **Number-led result**
   > 10,195 AI clips in one weekend, powered by clean energy
   Crusoe, https://www.crusoe.ai/resources/blog/10195-ai-clips-in-one-weekend-powered-by-clean-energy

2. **End-user moment opening**
   > A shopper uploads one photo. Ten seconds later, they're looking at themselves wearing a garment from a brand's catalog, rendered photorealistically rather than approximated on an avatar.
   Lambda, How SPREEAI trains the model behind photorealistic virtual try-on, https://lambda.ai/blog/how-spreeai-trains-the-model-behind-photorealistic-virtual-try-on

3. **Two-sentence contrast**
   > Hardware faults are unavoidable at the frontier of computing. How much they cost is not.
   Nscale, The GPU fleet that fixes itself, https://www.nscale.com/blog/the-gpu-fleet-that-fixes-itself

4. **Pivot from compute to experience**
   > But users don't experience compute.
   > They experience time.
   Nscale, Why AI performance is a full-stack question, https://www.nscale.com/blog/why-ai-performance-is-a-full-stack-question

5. **The problem at the edge of possible**
   > Training large video diffusion models at scale isn't just computationally expensive -- it can become impossible when your framework can't keep pace with your ambitions.
   Google Cloud (Lightricks), https://cloud.google.com/blog/products/media-entertainment/how-lightricks-trains-video-diffusion-models-at-scale-with-jax-on-tpu

6. **Hands-on "here's what we found"**
   > ByteDance's Seedream line has been on a tear. We spent a bunch of time throwing prompts at it. Here's what we found.
   Replicate, How to prompt Seedream 5.0, https://replicate.com/blog/how-to-prompt-seedream-5

7. **Reframe in "and, not or"**
   > It's not "build or buy." It's "build and buy."
   Lambda, Build and buy, https://lambda.ai/blog/build-and-buy-why-the-smartest-ai-teams-do-both

8. **Studio-craft precision (what was built, exactly)**
   > We built a short action film -- a 1930s pickup racing a steam freight train through a desert town, and jumping over it -- where everything is exactly what was designed upstream
   fal, From clay 3D render to a real action short, https://blog.fal.ai/from-clay-3d-render-to-a-real-action-short-a-3d-to-ai-pipeline-with-total-control/

## 5. Proof rules

**Proof hierarchy (strongest first):**
1. Reproducible artifact: open-source code, manifests, weights or a replication recipe (Lambda benchmark code, fal LoRA on Hugging Face, Crusoe manifests, Azure "How to replicate").
2. Before/after table with the baseline in its own column (Crusoe "| Cost per video | ~$2.94 | ~$1.96 |").
3. Named engineer or scientist quotes with specific numbers (Amazon Science: "the 3D-RoPE kernel went from five seconds to 1.8 milliseconds").
4. Iteration counts and operating detail ("200+ scored keyframe candidates ... 33 validated keyframes, 132 render-to-real videos"; "~226 GPU-hours").
5. Peer review or academic partners (Lambda EdiVal-Agent, ICLR 2026).
6. Engineering-productivity metrics that read as authentic ("doubling the number of pull requests we could merge in a week").

**Framing rules seen in the strongest posts:**
- State the unit and the scope: per request, per layer, per video, per GPU-hour.
- Split combined gains into their parts when several changes contribute (latency 1.7x and "more than halved peak memory usage" reported separately).
- Admit a modest gap before making the scale argument (Crusoe: "At first glance the cost difference appears modest").
- Attribute results to the combined stack when the customer's own code contributed (Amazon Science frames it as a "Reactor-AWS collaboration").

**Credible vs inflated:**
- Credible: ms before and after; a named failure rate ("under 1%"); "without a single hardware-related failure" when paired with a duration ("for days").
- Inflated: rules of thumb with no source ("for 90% of people and 90% of tasks, open weights will do the job"); process descriptions with no metric (Nscale self-healing fleet); dated methodology on an evergreen page (Lambda benchmarks still citing 2022 and 2023 runs); a generalizability claim without evidence ("a result the teams say generalizes across autoregressive diffusion models").

## 6. Voice rules

**Do**
- Let the customer's engineers speak in their own words, including humor: "It's supposed to be an N. Why does it have a carrot on top?" (SPREEAI)
- Translate the metric into what a reviewer sees: "Reviewers do not report that the texture entropy is off. They say the logo looks melted." (Lambda)
- Be candid: "The honest summary: this is not magic, it's a method." (fal)
- State scope and intent: "This project is not an argument against those models. It's an answer to one specific need: **total control**" (fal)
- Keep human approval explicit in creative workflows: "Human approval remains explicit for decisions involving creative intent, rights, brand, privacy, security, or material business impact." (Microsoft)
- Use imperative design principles for architects: "Test for reliability, quality, latency, cost, and safe failure, not only model performance." (Microsoft)
- Concede the counterpoint: "None of this is a knock on frontier models. They're exceptional, and for frontier work they're the answer." (Lambda)

**Don't**
- Don't write proof-free thought leadership (CoreWeave's 2024 entertainment post has none).
- Don't bury compute in one clause when compute is the story (Microsoft's "NVIDIA accelerated computing on Microsoft Azure provides the performance required").
- Don't use fan slang for enterprise audiences ("You can make movies with this thing." works for Replicate creators, not for a studio CTO).
- Don't frame peers as commodities in customer-facing posts ("One is a commodity. The other is a platform." is investor copy).
- Don't let a docs page go stale; date the methodology.

## 7. CTA patterns

**What competitors pair with deep-dives and docs:**
- Builder question plus two links: "Building a generative video pipeline of your own? Explore Crusoe Cloud, or talk to our team." (Crusoe)
- Sizing conversation: "To request a sizing conversation, talk to our team." (Lambda)
- Run the artifact: hosted endpoint plus Hugging Face weights (fal); "Try Seedance 2.0 on Replicate".
- Install command: "npx skills add replicate/skills" (Replicate changelog).
- Community: "Reach out via GitHub; jaxstack.ai" (Google Lightricks).
- Subscribe: LinkedIn newsletter (Nscale).
- Many research and editorial posts carry no CTA (Amazon Science, Lambda EdiVal). Acceptable for research; a miss for customer deep-dives.

**Nebius CTA set (Copy Kit, section 8) that fits:**
- Training deep-dive: **Plan capacity for your next training run.**
- Serving or real-time deep-dive: **Evaluate your model-serving deployment.**
- Pipeline or benchmark post: **Benchmark your game AI or media workload.**
- Architecture posts touching IP and access: **Review your IP and data-protection requirements.**
- Docs and cookbooks: a runnable link (docs page, repo, endpoint) as primary, the Copy Kit CTA as secondary.

## 8. Excerpt bank

> A shopper uploads one photo. Ten seconds later, they're looking at themselves wearing a garment from a brand's catalog, rendered photorealistically rather than approximated on an avatar.

Lambda, How SPREEAI trains the model behind photorealistic virtual try-on, https://lambda.ai/blog/how-spreeai-trains-the-model-behind-photorealistic-virtual-try-on
Why it works: the reader sees the product moment before any infrastructure appears.

> Reviewers do not report that the texture entropy is off. They say the logo looks melted.

Lambda, SPREEAI, https://lambda.ai/blog/how-spreeai-trains-the-model-behind-photorealistic-virtual-try-on
Why it works: turns an ML metric into the failure a customer actually notices.

> "In the work we did, the 3D-RoPE kernel went from five seconds to 1.8 milliseconds, cache copies from 23 milliseconds to 1.9 milliseconds per layer, and attention transposes were eliminated entirely by fusing them into the attention kernel," Wu noted.

Amazon Science, A kernel-centric path to real-time video generation on Trainium, https://www.amazon.science/blog/a-kernel-centric-path-to-real-time-video-generation-on-trainium
Why it works: before/after in ms, per layer, in a named scientist's voice.

> The result: 10,195 uniquely personalized flag clips and thousands of AI-generated cinematic transitions, produced in days, not weeks, with a fraction of the manual effort traditionally required.

Crusoe, 10,195 AI clips in one weekend, https://www.crusoe.ai/resources/blog/10195-ai-clips-in-one-weekend-powered-by-clean-energy
Why it works: result up front, in production units a creative team counts.

> A small subset of names, under 1%, mostly accented characters and unique spellings, needed image plates from an alternative image generation tool.

Crusoe, 10,195 AI clips in one weekend, https://www.crusoe.ai/resources/blog/10195-ai-clips-in-one-weekend-powered-by-clean-energy
Why it works: a quantified failure makes every other number more believable.

> 200+ scored keyframe candidates reviewed with overlays, 33 validated keyframes, 132 render-to-real videos

fal, From clay 3D render to a real action short, https://blog.fal.ai/from-clay-3d-render-to-a-real-action-short-a-3d-to-ai-pipeline-with-total-control/
Why it works: iteration counts show the real work behind the output.

> The honest summary: this is not magic, it's a method.

fal, From clay 3D render to a real action short, https://blog.fal.ai/from-clay-3d-render-to-a-real-action-short-a-3d-to-ai-pipeline-with-total-control/
Why it works: humility that a studio audience trusts more than a claim.

> These changes delivered linear scaling that translates to 40% more training steps per day -- directly accelerating model development and time to market.

Google Cloud (Lightricks), https://cloud.google.com/blog/products/media-entertainment/how-lightricks-trains-video-diffusion-models-at-scale-with-jax-on-tpu
Why it works: an engineering metric with a unit, tied straight to a business result.

> The goal isn't the lowest possible TTFT. It's the right balance of latency, throughput, and cost for the workload.

Nscale, Why AI performance is a full-stack question, https://www.nscale.com/blog/why-ai-performance-is-a-full-stack-question
Why it works: rejects the benchmark race and speaks to the buyer's real trade-off.

> Test for reliability, quality, latency, cost, and safe failure, not only model performance.

Microsoft, Inside Orchestrated Media Intelligence, https://techcommunity.microsoft.com/blog/telecommunications-industry-blog/inside-orchestrated-media-intelligence-the-technology-behind-connected-media-wor/4553782
Why it works: an imperative design principle an architect can adopt as a checklist line.

> Reserved compute at a fixed dollar-per-GPU-per-hour is a known number for the term. An API bill moves with usage, and with price changes you don't control.

Lambda, Build and buy, https://lambda.ai/blog/build-and-buy-why-the-smartest-ai-teams-do-both
Why it works: a plain economic mechanism, no adjectives.

> Replicate now publishes agent skills, a collection of markdown instruction files that give coding assistants expert knowledge about working with AI models on Replicate.

Replicate, Changelog, https://replicate.com/changelog
Why it works: treats coding assistants as a distribution channel for docs.

> Using throughput instead of Floating Point Operations per Second (FLOPS) brings GPU performance into the realm of training neural networks.

Lambda, NVIDIA GPU benchmarks, https://lambda.ai/gpu-benchmarks
Why it works: an evergreen hub that explains its own methodology, with open code.

> The manifests are open source, so none of it has to be taken on faith.

Crusoe, LinkedIn ad for MLPerf Inference v6.1 (type 14, adjacent), https://www.linkedin.com/ad-library/detail/1628598156
Why it works: the single best replication line in the set.

## 9. Anti-patterns observed

- **Proof-free POV.** CoreWeave's entertainment post: "Proof devices: none. Pure POV." Nebius deep-dives must carry at least one measured result.
- **Process without a metric.** Nscale's self-healing fleet describes "hardware that returns to service in hours rather than days" with no measured number.
- **Unsourced rules of thumb.** "for 90% of people and 90% of tasks, open weights will do the job" (Lambda).
- **Unevidenced generalization.** "a result the teams say generalizes across autoregressive diffusion models" (Amazon Science).
- **Stale evergreen docs.** Lambda's benchmark hub, observed 2026-09-28, "methodology still cites 2022 and 2023 runs."
- **Compute hidden in one clause** in an M&E architecture post (Microsoft), when the vendor's own value is compute.
- **Aphorisms aimed at peers** in customer content ("One is a commodity. The other is a platform." CoreWeave).
- **Coined, ungrounded concepts** ("orchestrated media intelligence", "metal-to-token observability"). Nebius must use named concepts from its framework.
- **Casual creator slang and humor hooks** for enterprise audiences ("AI video used to be utterly bad.").

## 10. Nebius rules for this asset

**Adapting the skeletons for M&E**
- Open every customer deep-dive on the end-user moment in the customer's product (a player, a viewer, a designer), then name the model's hard problems, then the infrastructure. This follows the framework's persona guidance: the AI Builder wants "productive GPUs and direct engineering support"; the story should show both.
- The co-engineering pillar is the natural deep-dive subject: "Work with engineers who understand the infrastructure behind the model." (framework, section 2). The "what did not work" section is where joint debugging becomes visible.
- Keep results scoped to the customer's reported workload and baseline (Copy Kit, section 9). Attribute combined results jointly when the customer's code contributed.
- Additive framing throughout: the customer added a workload on Nebius; nothing in the post implies they left another provider. Wubble's GCP integration (archived register E6) is an example of a multicloud fit to name where relevant.
- Address creative-labor and IP concerns directly in content-production stories, using the Own your intelligence pillar and documented controls only (no absolute safety claims).

**Evidence that typically feeds a Nebius deep-dive (archived register IDs in brackets)**
- Recraft training [E2]: 20B image model; joint NCCL/RDMA corrections; 4x fabric throughput and approximately 6x faster training after the specific corrections. Ideal for a "what we fixed" deep-dive; keep the two gains separate.
- Recraft V4 [E3]: Blackwell migration with minimal code changes; fault detection and checkpoint recovery.
- Higgsfield [E1]: first training run started in under an hour (started, not completed).
- Krisp [E5]: 50 to 80% faster training versus its familiar A100 baseline; final models run on devices.
- Dubformer [E4]: speech pipeline, localization in 70+ languages; a secondary, scoped example.

**Docs-as-marketing for Nebius**
- Cookbooks and quickstarts: one runnable recipe per M&E workload family in the framework's section 4 tables (for example, a diffusion training recipe on Managed Soperator, a batch media-processing recipe on Serverless AI Jobs). Use Copy Kit product positioning sentences; do not describe Endpoints as scale-to-zero.
- Benchmark hub: if built, date every run and link the code, the lesson from Lambda's stale hub.
- Agent-readable layer: Nebius already markets an MCP Server (framework, Enterprise controls row). A machine-readable summary on each deep-dive and doc is consistent with that. Treat it as a format recommendation, not a product claim.

**How Nebius's own recent posts compare (Nebius Blog Corpus)**
- Recent Nebius engineering posts are strong on method: the WEKA shared KV cache benchmark (2026-09-24) states "What the benchmark held constant" and reports p50 and p95 TTFT against the HBM-only baseline; the PyTorch DeepSeek V3 recipe (2026-07-23) and speculative-decoder posts (2026-08-06, 2026-07-20) are recipe-grade.
- Gap: none of these opens on an M&E end-user moment or is co-authored with a media-model customer. The SPREEAI and Monks formats are the missing layer.

**Illustrative Nebius outline (customer co-authored training deep-dive)**
1. Headline: How [customer] trains [model type] on Nebius
2. Summary: [what was trained, for whom, result from evidence register with baseline].
3. End-user moment: [what a designer or player sees in the customer's product].
4. What the model has to get right: [3 to 5 customer-named problems].
5. The result: [scoped metric, e.g. Recraft: 4x fabric throughput and approximately 6x faster training after joint network and software corrections].
6. Why Nebius: Work with engineers who understand the infrastructure behind the model. (framework) + [customer quote with permission].
7. Setup: [GPU type, node count, orchestration (Managed Soperator or Managed Kubernetes), storage].
8. Method: [phases].
9. By the numbers / Before vs after: [table with baseline column, every row tagged with evidence ID].
10. What did not work: [customer-approved account of failures and fixes].
11. Replicate it: [docs link, config, repo].
12. Close: [customer forward-looking quote].
13. CTA: Plan capacity for your next training run.

## 11. Skill spec hooks

**Inputs the skill must collect before drafting**
- Sub-type (A to F) and target persona (AI Builder or Enterprise AI Leader).
- Customer name, co-author names and titles, and written publication permission.
- The end-user moment, described by the customer.
- The model's hard problems in the customer's words (3 to 5).
- Setup: hardware, node counts, orchestration, storage, software versions, region.
- Each metric with its baseline, unit, configuration and evidence ID or source link.
- What did not work, approved by the customer.
- Replication assets: repo, config, docs links; or a statement that none exist.
- For cookbooks: exact inputs (prompts, code, configs) and outputs, and known limitations.
- The Copy Kit CTA and any runnable link.
- Machine-readable summary fields: page type, workload, hardware, key result with source, replication link, primary CTA.

**Lint checklist**
- No em-dash (U+2014) anywhere.
- Headline 6 to 14 words; contains a number or a named end-user outcome.
- First 120 words contain no GPU SKU (sub-types A and B).
- At least one table with a baseline column (sub-types A and B).
- Every metric has unit, baseline and source ID in the same sentence or table row.
- A "What did not work" section exists and is at least 60 words (sub-types A and B).
- A "Replicate it" section exists with at least 3 steps or links, or an explicit "not reproducible because" note.
- Every setup item names a version or size (no bare "latest GPUs").
- Combined gains are attributed jointly when the customer's code contributed.
- No rule-of-thumb percentage without a source.
- No rip-and-replace language ("migrated off", "replaced [provider]", "legacy cloud").
- No coined term absent from the framework or Copy Kit.
- Methodology date stated for any benchmark or docs page.
- Primary CTA from the Copy Kit set or a runnable link; at most two CTAs.
- Machine-readable summary block present and matches the body's key result.
