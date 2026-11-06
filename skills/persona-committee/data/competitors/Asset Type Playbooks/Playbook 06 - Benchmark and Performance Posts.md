---
title: Playbook - Benchmark and Performance Posts
asset_types: [06, 05, 07]
created: 2026-09-28
status: draft for approval
evidence_base: 11 type-06 entries across 6 companies (Azure, OCI, fal, Baseten, CoreWeave, Lambda), plus 5 benchmark-style type-05 launches (AWS Trainium3, Azure GB300 launch and GA, Microsoft Fairwater) and 6 performance-led type-07 deep-dives (Amazon Science Reactor kernels, Google Lightricks JAX, Lambda SPREEAI, Crusoe Monks x Boomtown, Nscale TTFT, Nscale self-healing fleet)
---

# Playbook - Benchmark and Performance Posts

## 1. Job of this asset

A benchmark or performance post is read by ML infrastructure leads, research engineers and technical founders who are comparing providers on evidence, and by analysts who cite it later. It sits at consideration, and it feeds paid search, sales decks and battlecards for months. It must make the reader believe one result is real, repeatable and relevant to their own workload, and then give them a way to test it (replicate, trial, benchmark their job). A benchmark post that does not translate into "what this means for your workload" is a press release with a table.

## 2. What the market does, by tier

**Specialist GPU clouds (CoreWeave, Lambda)**
- CoreWeave runs MLPerf as a campaign: a round blog with a one-sentence result lede, a "production, not a side cluster" credibility line, a "what this means for customers" section segmented by model size, and an evergreen /lp/ landing page that its utm parameters suggest is funded through NVIDIA MDF paid search.
- CoreWeave discloses weaker numbers when they help credibility (scaling efficiency "76.5% per-doubling"), and narrows the field to claim leads ("the highest server throughput among cloud providers").
- Lambda is the most candid: it publishes negative deltas ("Server dipped -1.6% vs. the prior best") and second places ("ranks second of four submissions"), plus heavy methodology and category firsts.
- M&E variant: Lambda's MLPerf Inference v5.1 post is the only image-generation (SDXL) benchmark marketing in the set. CoreWeave frames the multimodal Qwen3-VL result for "production search and catalog use cases."

**Inference platforms (fal, Baseten)**
- Engineer-to-engineer posts about a named gen-media model: fal on Ideogram V4 (2.75 s to 0.44 s), Baseten on Wan 2.2 (53.6x), fal on H3 Max (5-second video in under 3 seconds).
- They put the result in the first sentence, decompose the speedup into multiplicative factors, give cost per creative unit ("cost per video"), and include an honest failure or trade-off section ("What did not work", "Timestep distillation is a lossy optimization").
- Third-party leaderboards (Artificial Analysis, Design Arena) back quality claims. Quality is a gate: "An optimization only shipped if the model kept its rank in our quality evaluations."
- M&E variant: these are the most M&E-relevant benchmark posts in the market, because the workload is image and video generation.

**Hyperscalers (Azure, OCI, AWS, Google)**
- OCI's FLUX.1 MLPerf post is the most borrowable asset in the set for M&E: a verified result on a text-to-image diffusion workload, framed around repeatability ("ten runs, ten convergences"), with "Key takeaway" callouts and an explicit media and advertising framing.
- Azure headlines a round number from an unverified MLPerf harness ("1,100,000 tokens/s") with a third-party observer quote (Signal65) and a "how to replicate" section, then discloses "Result not verified by MLCommons Association."
- Azure and AWS sequence launch, then benchmark, then GA (Azure GB300: Oct 9 launch, Nov benchmark, Nov 18 GA). AWS puts benchmark claims in customer mouths (Decart "4x higher frame throughput").
- Amazon Science and Google publish customer-co-authored performance deep-dives (Reactor kernels in ms; Lightricks "40% more training steps per day").

**General and specialist-B clouds (Crusoe, Nscale)**
- Evidence here is thin for type-06 proper. Crusoe's Monks x Boomtown post is a production benchmark in all but name (GPU-hours, cost per video, before-vs-after table). Nscale writes performance education (TTFT perception thresholds) without its own measured results.

## 3. The winning skeleton

Target total: 900 to 1,800 words. Engineering posts can run longer when the methodology earns it.

1. **Headline** (8 to 16 words): the result, the workload and the hardware. Modeled on Lambda v5.1 ("LLM performance up 15.4%: MLPerf v5.1 confirms...") and OCI FLUX.1 ("Predictable AI Training at Scale: First FLUX.1 MLPerf on OCI's 512 AMD Instinct GPUs").
2. **Result in the first sentence** (1 sentence, 20 to 45 words): number, unit, baseline, workload, hardware, verification status. Modeled on fal Ideogram, Baseten Wan 2.2, CoreWeave DeepSeek-V3.
3. **Summary box or TL;DR** (3 to 5 bullets): headline result, repeatability or variance, cost translation, the one caveat. Modeled on OCI FLUX.1 summary box and Baseten TL;DR.
4. **Why this workload matters** (60 to 120 words), in the buyer's industry language. Modeled on OCI FLUX.1 "Why text-to-image training matters" and CoreWeave "No benchmark hits every layer of an AI cloud simultaneously like DeepSeek-V3."
5. **The one equation or framing** (1 to 3 sentences) that organizes the whole post. Modeled on fal Ideogram ("the cost of an image is how many forward passes the diffusion transformer runs, times how expensive each pass is.").
6. **System under test** (spec table, 6 to 12 rows): GPUs, node count, interconnect, storage, software stack, precision. Modeled on OCI FLUX.1 platform table and Lambda "System under test".
7. **Results table** (3 to 10 rows) including the prior round or baseline and any negative delta. Modeled on Lambda v5.1 (SDXL row plus the -1.6% Server row) and CoreWeave landing page (27.33 to 9.77 minutes).
8. **Repeatability and variance** (40 to 100 words): run-to-run spread, number of runs, convergence. Modeled on OCI FLUX.1.
9. **How we did it** (2 to 5 subsections, 80 to 200 words each), each ending with a "Key takeaway" line and, for speedups, the factor it contributed. Modeled on OCI FLUX.1 and Baseten Wan 2.2.
10. **What did not work / trade-offs** (60 to 150 words). Modeled on fal Ideogram ("The catch: FP4 costs image quality", "What did not work") and Baseten ("Timestep distillation is a lossy optimization").
11. **What this means for customers** (3 segments, 40 to 80 words each), segmented by model size, workload or buyer. Modeled on CoreWeave DeepSeek-V3 and Lambda v5.1.
12. **How to replicate** (numbered steps or a repo link). Modeled on Azure GB300.
13. **Footnotes** (verification ID, division, date, disclaimer). Modeled on OCI FLUX.1 entry and Azure MLPerf footnote.
14. **CTA split by entry point** (2 to 4 CTAs). Modeled on fal H3 Max ("Pick the entry point that matches where you are:") and CoreWeave ARENA.

## 4. Headline and opening formulas

**F1. Result in the first sentence** (mandatory opener)
> At 1K resolution, a generation that used to take 2.75 s now renders in 0.44 s, a 6x speedup with no visible quality loss.

fal, Serving sub-second Ideogram V4 without quality loss, https://blog.fal.ai/serving-sub-second-ideogram-v4-without-quality-loss/
> We run Wan 2.2 video generation in 2.75 seconds per clip, a 53.6x improvement over the baseline implementation.

Baseten, Real-time video generation inference on Baseten, https://www.baseten.co/blog/real-time-video-generation-inference-on-baseten/

**F2. Verified result with full scope in one sentence**
> Oracle Cloud Infrastructure (OCI) has achieved the first MLPerf® Training FLUX.1 results on AMD Instinct MI300X GPUs1 -- training a modern text-to-image diffusion transformer across 64 OCI bare metal BM.GPU.MI300X.8 nodes, 512 GPUs in total, with a verified time-to-train of 74.44 minutes and every submitted run converging to the benchmark's quality target.

OCI, Predictable AI Training at Scale, https://blogs.oracle.com/ai-and-datascience/predictable-ai-training-at-scale

**F3. Metric-in-headline with the confirming authority**
> LLM performance up 15.4%: MLPerf v5.1 confirms NVIDIA HGX B200 on Lambda is built for enterprise inference

Lambda, https://lambda.ai/blog/lambda-mlperf-inference-v5.1

**F4. Repeatability as the headline** ("predictable" beats "fastest")
> Repeatable at scale: all ten runs reached the 0.586 validation-loss quality target, within a 5.53-minute spread -- run-to-run variation under 8% across 512 GPUs.

OCI, https://blogs.oracle.com/ai-and-datascience/predictable-ai-training-at-scale

**F5. Why the benchmark is hard, then the claim**
> No benchmark hits every layer of an AI cloud simultaneously like DeepSeek-V3. ... if your platform has a weak point, this workload finds it.

CoreWeave, https://www.coreweave.com/blog/coreweave-trains-deepseek-v3-in-two-minutes

**F6. Workload-first education, then claim**
> A token generated by a text-only model does not place the same demands on infrastructure as one generated by a multimodal or MoE reasoning model.

CoreWeave, MLPerf Inference v6.1 blog, https://www.coreweave.com/blog/coreweave-leads-cloud-providers-in-mlperf-r-inference-v6-1-performance-with-nvidia-blackwell-ultra

**F7. Problem hook, then result**
> Inference at scale is still too slow. Large models often stall under real-world load, burning time, compute, and user trust. That's the problem we set out to solve.

Lambda, https://lambda.ai/blog/lambda-mlperf-inference-v5.1

**F8. Customer-voiced before/after in ms** (co-authored deep-dive)
> "In the work we did, the 3D-RoPE kernel went from five seconds to 1.8 milliseconds, cache copies from 23 milliseconds to 1.9 milliseconds per layer, and attention transposes were eliminated entirely by fusing them into the attention kernel," Wu noted.

Amazon Science, A kernel-centric path to real-time video generation on Trainium, https://www.amazon.science/blog/a-kernel-centric-path-to-real-time-video-generation-on-trainium

## 5. Proof rules

**Proof hierarchy that recurs (strongest first)**
1. Verified MLPerf result with entry ID, reported with variance across all runs (OCI FLUX.1).
2. Verified MLPerf result with round-over-round delta and honest weak spots (Lambda v5.1 negative delta; CoreWeave 76.5% per-doubling efficiency).
3. Named-model engineering result with before/after, multiplicative factors, cost per unit and a public demo (Baseten Wan 2.2, fal Ideogram).
4. Third-party leaderboard ranking for quality (fal H3 Max: Artificial Analysis and Design Arena).
5. Customer-voiced performance numbers (AWS Decart "up to 4x higher frame throughput"; Amazon Science Reactor kernel timings).
6. Unverified harness result plus a third-party observer (Azure GB300 with Signal65). Weak as a headline.
7. Unsourced superlatives ("10X the performance of the world's fastest supercomputer today", Microsoft Fairwater). Unusable.

**MLPerf footnoting**
- Always state: benchmark name and version, division (Closed or Open), scenario (Offline, Server), model, verification status and entry ID where assigned. OCI cites a verified FLUX.1 entry; Azure prints "Unverified MLPerf® v5.1 Inference Closed Llama 2 70B offline. Result not verified by MLCommons Association."
- Use the registered mark "MLPerf®" on first mention (OCI, CoreWeave, Azure all do).
- Nebius headlines only verified results. An unverified run may appear in the body, clearly labelled, never in the H1, first sentence, stat tile or ad.
- Open-division results are labelled as such, with methodology (Lambda v6.1 agentic inference).

**How numbers are framed**
- Baseline first: every speedup names what it is faster than (prior round, prior GPU generation, the baseline implementation, the customer's previous framework).
- Multiplied factors: when several optimizations stack, show each factor and the product. "These improvements are multiplicative and together result in a 53.6x speedup in video generation speed, going from more than two minutes to less than three seconds." (Baseten). The factors must multiply to the headline number; the lint checks it.
- Cost per creative unit: translate throughput into the unit the M&E buyer budgets in. "from five cents to less than one-sixth of a cent per video (a 31x reduction in cost)." (Baseten); "~$2.94 traditional vs ~$1.96" per video (Crusoe Monks x Boomtown). Our framework's equivalent units: "a moderated session, accepted asset or finished minute of content" (Copy Kit value block).
- Per-GPU economics: "Per-GPU throughput maps directly to inference economics: At a given GPU price, serving more tokens per accelerator can reduce infrastructure cost per token." (CoreWeave). Note the hedge "can reduce".
- Quality held constant: a speed claim on a generative model states the quality check ("no visible quality loss", "kept its rank in our quality evaluations").
- Variance: report the spread, not just the best run (OCI "within a 5.53-minute spread").
- Scale honesty: disclose the weaker efficiency number alongside the strong one (CoreWeave "89.6% ... 76.5%").

**Credible vs inflated**
- Credible: negative deltas, second places, small spreads disclosed ("the entire spread from first (64.63 q/s) to fourth (64.608 q/s) is a few hundredths of a query per second", Lambda); "production, not a side cluster" when true; a replicate section; a small-cluster result that widens relevance (CoreWeave 64-GPU).
- Inflated: narrowed fields presented as leads ("among cloud providers", "Only 8× B200 + Qwen3 VL submission"); "first" in a category of one; round-number records from unverified runs; "weeks instead of months" with no source (Azure GB300 launch).

## 6. Voice rules

**Do**
- Write engineer to engineer, in plain sentences. "On an NVIDIA B200 GPU, 4-bit inference accesses roughly 4x higher tensor core throughput than BF16." (Baseten).
- Name the catch in a heading. "The catch: FP4 costs image quality" (fal). "FP4 is fast, but naive FP4 looked visibly worse than bf16" (fal).
- End sections with a "Key takeaway" line. "Key takeaway: the measured loop spends its time on the diffusion transformer, optimizer, and collectives -- not on input preprocessing." (OCI).
- Use short rhythm to land the point. "That consistency is the real story for production teams: ten runs, ten convergences, all within a five-and-a-half-minute window." (OCI).
- Frame the footprint as an operating point. "the 512-GPU footprint used here is an operating point, not a ceiling." (OCI).
- Translate every result for a named buyer. "For customers evaluating inference infrastructure, two measures matter most: tokens per GPU1 and time to production." (CoreWeave).
- Take the consultative stance. "Not all workloads are the same and the use of the premium GPU accelerators should be based on the specific use case." (OCI).
- Address brand safety for generative media where relevant. "Video generation models have the potential for misuse across multiple vectors." (Baseten).

**Don't**
- Don't use filler superlatives ("unprecedented performance", Azure GB300; "unprecedented" and "unmatched" in the Azure GA post).
- Don't bury the result under context. The first sentence carries the number.
- Don't close with a challenge that implies the reader's current provider is failing ("Lambda GPU Cloud is ready. Is your stack keeping up?"). It reads as displacement.
- Don't roadmap-tease unannounced hardware in a results post.

## 7. CTA patterns

**Observed**
- Try before committing: "try CoreWeave ARENA where you can assess your workload performance and cost before committing to production" (CoreWeave).
- Replicate: Azure's "How to replicate the results" section.
- Persona-split entry points: "Everything above is available today. Pick the entry point that matches where you are:" (fal H3 Max).
- Time-boxed demo plus talk: Baseten's time-limited demo, "Talk to us", newsletter.
- Deploy: "Spin up a 1-Click Cluster or deploy a Private Cloud." (Lambda).
- Whitepaper download on the evergreen landing page (CoreWeave /lp/).

**Nebius CTA set (Copy Kit section 8)**
- Primary for every benchmark post: **Benchmark your game AI or media workload.**
- Training results: **Plan capacity for your next training run.**
- Inference results: **Evaluate your model-serving deployment.**
- Closing copy (approved): "Start with one model or production workload. Define the performance, cost and control requirements, then evaluate Nebius against them."
- Secondary: link to the replication recipe or repo, and to the relevant Nebius customer story.

## 8. Excerpt bank

> Repeatable at scale: all ten runs reached the 0.586 validation-loss quality target, within a 5.53-minute spread -- run-to-run variation under 8% across 512 GPUs.

OCI, Predictable AI Training at Scale: First FLUX.1 MLPerf on OCI's 512 AMD Instinct GPUs, https://blogs.oracle.com/ai-and-datascience/predictable-ai-training-at-scale
Why it works: repeatability is the claim production teams care about, and it is harder to fake than a best run.

> Text-to-image generation has moved from novelty to production workloads. Media, advertising, e-commerce, and design teams now train and fine-tune diffusion models on proprietary data.

OCI, same asset, same URL
Why it works: frames an MLPerf result in media and advertising language, not benchmark language.

> At 1K resolution, a generation that used to take 2.75 s now renders in 0.44 s, a 6x speedup with no visible quality loss.

fal, Serving sub-second Ideogram V4 without quality loss, https://blog.fal.ai/serving-sub-second-ideogram-v4-without-quality-loss/
Why it works: result, baseline, factor and quality check in one sentence.

> the cost of an image is how many forward passes the diffusion transformer runs, times how expensive each pass is.

fal, same asset, same URL
Why it works: one equation organizes every optimization that follows.

> These improvements are multiplicative and together result in a 53.6x speedup in video generation speed, going from more than two minutes to less than three seconds.

Baseten, Real-time video generation inference on Baseten, https://www.baseten.co/blog/real-time-video-generation-inference-on-baseten/
Why it works: a large factor becomes believable when it is shown as a product of smaller ones, with the absolute before and after.

> from five cents to less than one-sixth of a cent per video (a 31x reduction in cost).

Baseten, same asset, same URL
Why it works: cost per creative unit, the number a gen-media product owner actually budgets.

> Timestep distillation is a lossy optimization.

Baseten, same asset, same URL
Why it works: a four-word admission that earns trust for everything else.

> Server dipped -1.6% vs. the prior best but still matched the median

Lambda, MLPerf Inference v5.1, https://lambda.ai/blog/lambda-mlperf-inference-v5.1
Why it works: publishing the negative result shows the table was not cherry-picked.

> Our Server result of 64.624 queries/s ranks second of four submissions, in a field where the entire spread from first (64.63 q/s) to fourth (64.608 q/s) is a few hundredths of a query per second.

Lambda, MLPerf Inference v6.1, https://lambda.ai/blog/mlperf-inference-v6.1
Why it works: honest placement, and it teaches the reader that small spreads are not meaningful wins.

> The benchmark was run on the same production infrastructure CoreWeave customers rely on every day, not a benchmark-only side cluster or specially tuned environment.

CoreWeave, MLPerf Training v6.0 blog, https://www.coreweave.com/blog/coreweave-trains-deepseek-v3-in-two-minutes
Why it works: pre-empts the "hero cluster" objection. Use only if literally true for Nebius.

> Scaling from 2,048 to 4,096 GPUs reached 89.6% per-doubling efficiency, and scaling from 4,096 to 8,192 GPUs reached 76.5% per-doubling efficiency.

CoreWeave, MLPerf results landing page, https://www.coreweave.com/lp/mlperf-benchmark-results
Why it works: discloses the weaker number next to the strong one.

> An optimization only shipped if the model kept its rank in our quality evaluations.

fal, H3 Max: built with fal inference and training, https://blog.fal.ai/h3-max-built-with-fal-inference-and-training/
Why it works: quality as a gate on speed, the concern every video-model buyer has.

> Unverified MLPerf® v5.1 Inference Closed Llama 2 70B offline. Result not verified by MLCommons Association.

Azure, Breaking the Million-Token Barrier, https://techcommunity.microsoft.com/blog/azurehighperformancecomputingblog/breaking-the-million-token-barrier-the-technical-achievement-of-azure-nd-gb300-v/4466080
Why it works (as a footnote model): complete, compliant labelling. Why it fails (as a headline source): the H1 rests on this unverified run.

> | Total compute | ~226 GPU-hours across the cluster |

Crusoe, 10,195 AI clips in one weekend (Monks x Boomtown), https://www.crusoe.ai/resources/blog/10195-ai-clips-in-one-weekend-powered-by-clean-energy
Why it works: GPU-hours per production job is the performance number a content producer can plan with.

## 9. Anti-patterns observed

- **Headline from an unverified run.** Azure GB300 "1,100,000 tokens/s" sits in the H1 while the footnote says "Result not verified by MLCommons Association."
- **Narrowed-field leads.** "the highest server throughput among cloud providers" (CoreWeave v6.1); "Only 8× B200 + Qwen3 VL submission" (Lambda v6.1). Category-of-one claims invite scrutiny.
- **"Only" in a benchmark headline.** "Train bigger and serve faster on the only AI cloud leading MLPerf in both training and inference" (CoreWeave /lp/). Nebius does not use "only".
- **Unsourced multipliers.** "In fact, it will deliver 10X the performance of the world's fastest supercomputer today" (Microsoft Fairwater); "The massive scale clusters with Blackwell Ultra GPUs will enable model training in weeks instead of months" (Azure).
- **Benchmark claims against a rival silicon class in a customer's mouth, with no method.** "Decart is achieving 4x faster inference for real-time generative video at half the cost of GPUs" (AWS Trainium3). Our counter is evidence-led GPU serving economics, not dismissal.
- **Displacement-flavored close.** "Lambda GPU Cloud is ready. Is your stack keeping up?" (Lambda v5.1).
- **Proof-free reliability posts.** Nscale's self-healing fleet post describes process with no measured metric.
- **Filler superlatives.** "unprecedented performance" (Azure GB300).

## 10. Nebius rules for this asset

**Adapting the skeleton**
- Lead with a verified result in the first sentence, with the footnote to match. Verified-only in H1, first sentence, stat tiles, ads and social.
- Pick M&E-relevant workloads where Nebius has them (image and video diffusion, multimodal inference, storage for media datasets, speech). Where the benchmark is an LLM, add the "What this means for media workloads" translation and keep it honest (SGLang E15 is "Adjacent evidence for optimizing text inference within media applications; not image/video-model performance").
- Report repeatability, not just peak. The ClusterMAX 3.0 findings give the same story in third-party words ("burn-ins run without errors"); see Playbook 18 for citation rules.
- Always include a trade-off or "what did not work" section. SemiAnalysis's storage finding is a model: a problem found, retuned, re-tested. Nebius's own blog already tells it that way ("Stress the storage. Find the problem. Fix it. Test again.").
- Translate to cost per creative unit using the framework's units ("a moderated session, accepted asset or finished minute of content"). Never compute a Nebius cost per unit the register does not carry; use a placeholder until a sourced calculation exists.
- For co-engineering results, credit the customer's contribution. TheStage AI (E11): "Gains combine partner algorithms and hardware; not a native Nebius feature." Recraft (E2): "specific intervention, not a hardware-only gain."
- Frame as additive: "Benchmark your workload", never "switch to".
- Nebius's own published benchmark posts are the source for any Nebius number (MLPerf Training 6.0, 2026-06-16; MLPerf Inference v6.1, 2026-09-16; MLPerf Storage v3.0, 2026-09-01; NVIDIA Exemplar Cloud on GB300 for training, 2026-04-29; Exemplar on H200, 2025-09-29; local copies in `~/Documents/Claude Code/Nebius Blog Markdown/Platform news/`). They are not in the M&E evidence register, so the skill must quote them exactly from the post, with the post's own footnotes, and flag them for the maintainer's approval before M&E use.

**Which framework elements feed it**
- Pillars: Build faster (training speed), Scale with confidence (repeatability, recovery).
- Value blocks: High-performance training with fewer disruptions; Engineering for the model's bottlenecks; Control over workload economics.
- Evidence IDs that are benchmark-shaped: E2 (Recraft fabric and training speed), E5 (Krisp vs A100 baseline), E7 (Photoroom 3x inference, comparison configuration unspecified), E11 (TheStage AI ~500 ms/image, 4x over earlier A100 framework), E15 (SGLang 2x throughput on one node).

**Guardrails from the Copy Kit (section 9)**
- Keep performance comparisons tied to their reported baseline. No universal cost, uptime, latency, capacity or egress advantage.
- Photoroom's 3x has no published comparison configuration: never put it in a stat tile or headline without that qualifier.
- Specialist-cloud comparison rule (framework section 6): "Compare results on your workload." No named-rival head-to-heads in Nebius's own voice.

**Illustrative Nebius outline (approved copy and placeholders only)**

- **H1:** [Verified result, workload, hardware, e.g. "[MLPerf benchmark and version]: [result] on [Nebius system]"]
- **First sentence:** [Result with number, unit, baseline, hardware, verification status, from the Nebius MLPerf post]
- **Summary box:** [headline result] / [run-to-run spread or number of runs] / [cost or throughput per GPU translation, sourced] / [one caveat]
- **Why this matters for media workloads:** Model makers need faster research cycles and viable serving economics. (framework section 1) + [workload-specific sentence]
- **System under test:** [spec table from the post]
- **Results table:** [rows including prior round and any negative delta]
- **Repeatability:** [variance data from the post]
- **How we did it:** 2 to 4 subsections, each ending "Key takeaway: [...]"
- **What did not work:** [honest trade-off from the engineering team]
- **What this means for customers:** Model makers / Content creation and distribution / Gaming (by workload, not deployment)
- **Customer proof sidebar:** Recraft trained a 20B-parameter image model on Nebius. Joint network and software corrections increased fabric throughput fourfold and training speed approximately sixfold. (E2)
- **Replicate:** [repo or recipe link]
- **Footnotes:** [MLPerf name, version, division, scenario, entry ID, date, MLCommons trademark line]
- **CTA:** Benchmark your game AI or media workload.

## 11. Skill spec hooks

**Inputs the future skill must collect before drafting**
- The benchmark source (MLPerf round and entry ID, internal run log, or published Nebius post) and its verification status.
- System under test (GPU, node count, interconnect, storage class, software versions, precision).
- Baseline for every comparison (prior round, prior GPU generation, baseline implementation, customer's prior setup).
- Number of runs and variance.
- For speedups: the list of optimizations and each factor.
- Quality check used for generative models (eval, leaderboard, human preference) and its result.
- The known trade-offs or failed approaches.
- Cost translation inputs, only if a sourced price and throughput exist.
- Target M&E audience and the evidence register rows or customer stories to pair.
- Replication artifact (repo, recipe, docs link).
- Approval owner for non-register Nebius numbers.

**Lint checklist**
- First sentence contains a number, a unit, a baseline word (from, vs, over, compared, prior) and the hardware name.
- Headline is 16 words or fewer.
- Headline, first sentence, stat tiles and any ad copy use only verified results; any "unverified" or "open division" result appears only in the body and is labelled.
- MLPerf appears with "®" on first mention, and a footnote lists version, division, scenario, model, verification status and entry ID.
- Every speedup names its baseline; where factors are listed, their product matches the headline factor within rounding.
- A variance or repeatability statement is present for training results.
- A "what did not work" or trade-off section exists.
- A "what this means for customers" section with 2 to 3 segments exists.
- Generative-model speed claims state the quality check.
- No "only", "first", "fastest", "unprecedented", "unmatched", "best" in Nebius's own voice unless it is the verified benchmark's own category label, quoted with its footnote.
- No named-rival comparison in Nebius's voice.
- Every Nebius number maps to a published Nebius post or an evidence register ID; unmapped numbers fail.
- Photoroom, TheStage AI, SGLang and Recraft numbers carry their register scope notes.
- CTA from the Copy Kit section 8 set; "Benchmark your game AI or media workload." present.
- No em-dash (U+2014) anywhere.
